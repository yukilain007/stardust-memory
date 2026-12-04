#!/usr/bin/env python3
"""把 Ombre Brain 的记忆库导出成记忆星云要的 stars.json。

只用 Python 标准库，不改记忆库里的任何文件。

用法：
    python3 tools/ob2stars.py <记忆库目录> [-o stars.json] [--with-text]

<记忆库目录> 就是 Ombre Brain 的 buckets 目录（里面有 permanent / dynamic / archive）。
默认只导出标题、日期、重要度、情绪这些「星星的样子」；加 --with-text 才会把正文、
「为什么记得」和标签一起导出，点星星时才看得到内容。

⚠️ 带 --with-text 导出的文件就是你的记忆原文。只在自己电脑上看，别传到公开网站，
   也别提交进 git（仓库的 .gitignore 已经忽略 stars.json）。
"""
import argparse, json, os, re, sys

SUBS = (('permanent', 'pin'), ('dynamic', 'live'), ('archive', 'old'))
STAMP = re.compile(r'^\d{4}-\d\d-\d\d \d\d-\d\d-\d\d ')


def front(path):
    """读 md 开头的 YAML 头（只认顶层 key: value 和简单列表），不依赖 pyyaml。"""
    try:
        with open(path, encoding='utf-8') as f:
            txt = f.read()
    except Exception:
        return None, ''
    if not txt.startswith('---'):
        return None, ''
    end = txt.find('\n---', 3)
    if end < 0:
        return None, ''
    meta, key = {}, None
    for ln in txt[3:end].splitlines():
        if not ln.strip():
            continue
        if not ln.startswith((' ', '-')) and ':' in ln:
            key, _, v = ln.partition(':')
            key, v = key.strip(), v.strip()
            meta[key] = v.strip('\'"') if v else []
        elif ln.startswith('- ') and key and isinstance(meta.get(key), list) and ': ' not in ln:
            meta[key].append(ln[2:].strip().strip('\'"'))
    return meta, txt[end + 4:].strip()


def num(v, d=0.0):
    try:
        return float(v)
    except Exception:
        return d


def main():
    ap = argparse.ArgumentParser(description='Ombre Brain 记忆库 → stars.json')
    ap.add_argument('buckets', help='Ombre Brain 的 buckets 目录')
    ap.add_argument('-o', '--out', default='stars.json', help='输出文件（默认 stars.json）')
    ap.add_argument('--with-text', action='store_true', help='连正文、为什么记得、标签一起导出（只在本机看）')
    a = ap.parse_args()
    if not os.path.isdir(a.buckets):
        sys.exit(f'找不到目录：{a.buckets}')
    items = []
    for sub, kind in SUBS:
        for dp, _, fs in os.walk(os.path.join(a.buckets, sub)):
            for fn in sorted(fs):
                if not fn.endswith('.md'):
                    continue
                m, body = front(os.path.join(dp, fn))
                if not m or not m.get('id'):
                    continue
                dom = m.get('domain') if isinstance(m.get('domain'), list) else []
                k = 'pin' if kind == 'pin' or m.get('pinned') == 'true' else kind
                it = {'id': m['id'],
                      'title': STAMP.sub('', m.get('title') or m.get('name') or '')[:40],
                      'k': k, 'imp': num(m.get('importance'), 5), 'val': num(m.get('valence'), .5), 'aro': num(m.get('arousal'), .5),
                      'c': str(m.get('created') or '')[:10], 'la': str(m.get('last_active') or '')[:10],
                      'n': int(num(m.get('activation_count'))), 'd': (dom or [''])[0]}
                if a.with_text:
                    it.update(body=body[:4000], why=m.get('why_remembered') or '', meaning=m.get('meaning') or '',
                              tags=m.get('tags') if isinstance(m.get('tags'), list) else [])
                items.append(it)
    with open(a.out, 'w', encoding='utf-8') as f:
        json.dump({'ok': True, 'items': items}, f, ensure_ascii=False)
    pins = sum(i['k'] == 'pin' for i in items)
    olds = sum(i['k'] == 'old' for i in items)
    print(f'导出 {len(items)} 颗星（钉住 {pins}，淡去 {olds}）→ {a.out}' + ('，带正文' if a.with_text else ''))


if __name__ == '__main__':
    main()
