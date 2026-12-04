# Stardust Memory ✦

**中文** · [English](README.en.md)

把照片挂上一棵粒子圣诞树，或者把你和 AI 的记忆点成一片星云。

两种玩法，都是单个 HTML 文件，打开就能玩，不需要构建，也不上传任何东西。

| | 照片圣诞树 · 手势版 `photo.html` | 记忆星云 `memory.html` |
|---|---|---|
| 给谁 | 想把今年的照片挂到树上的任何人 | 在用 [Ombre Brain](https://github.com/P0luz/Ombre-Brain)（或 [心潮·念](https://github.com/tianyupaipai-cmd/xinchao-nian) 内置版）的人 |
| 内容 | 自己上传的照片，点开能翻面写故事 | 每条记忆是一颗星 |
| 互动 | 拖动、缩放；电脑上可以开摄像头用手势 | 点星星看那段记忆；年度回放 |
| 背景 | 雪夜小镇 + 极光 | 树：雪夜小镇 + 极光；星云：猎户座 + 冬季银河 + 流星 |
| 音乐 | 摇滚版 Jingle Bells（现场合成） | 八音盒小旋律（现场合成） |

## 快速开始

```bash
git clone https://github.com/yukilain007/stardust-memory.git
cd stardust-memory
python3 -m http.server 8000
```

然后浏览器打开 <http://localhost:8000>。

> 为什么要起一个本地服务器？浏览器不允许 `file://` 打开的页面读 `stars.json`，也不给它用摄像头。`localhost` 和 HTTPS 网站都可以。

## 照片圣诞树 · 手势版

- 「＋ 上传照片」把照片挂到树上（最多 36 张）。照片只存在这台设备浏览器的 IndexedDB 里。
- 点照片放大，再点翻到背面写一句标题和背后的故事，自动保存在本机。
- 「聚成一棵树 / 散成星尘」切换形态；「♪ 音乐盒」放一首现场合成的摇滚版 Jingle Bells，也可以在「管理照片」里换成你自己的音乐。
- 链接后面加 `?to=名字`，标题上方会写「for 名字」，适合发给朋友。

### 手势（电脑 + 摄像头）

点右下角「✋ 手势」，允许摄像头后，右下角会出现一个镜像小窗：

| 手势 | 效果 |
|---|---|
| 🖐 张开手 | 散成星尘；照片打开时 = 关掉照片 |
| ✊ 握拳 | 聚成一棵树 |
| 👋 张开或握拳左右挪 | 转树 |
| ☝ 食指 | 屏幕上出现光标，指到的照片会亮 |
| 🤏 捏一下 | 打开指着的照片；再捏一下翻面 |

手势识别用的是 Google 的 [MediaPipe Hand Landmarker](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker)，程序和模型从公共 CDN 加载，**摄像头画面只在你的电脑里识别，不上传**。手离镜头半臂远、光线亮一点认得更准。

## 记忆星云（接 Ombre Brain）

### 1. 导出记忆

```bash
python3 tools/ob2stars.py /path/to/buckets -o stars.json
```

`/path/to/buckets` 是 Ombre Brain 的记忆库目录，里面能看到 `permanent/`、`dynamic/`、`archive/` 三个文件夹。用 Docker 跑的话，就是 compose 里挂到容器 `/app/buckets` 的那个宿主机目录。

- 默认只导出「星星的样子」：标题、日期、重要度、情绪、领域、被想起几次。
- 加 `--with-text` 会把正文、「为什么记得」和标签一起导出，点星星才看得到内容。
- 脚本只读，不会改记忆库里的任何文件。只用 Python 标准库。

> ⚠️ 带 `--with-text` 的 `stars.json` 就是你的记忆原文。只在自己电脑上看，**别放到公开网站，也别提交进 git**（`.gitignore` 已经忽略了 `stars.json`）。

### 2. 打开

把 `stars.json` 放在 `memory.html` 旁边，打开 <http://localhost:8000/memory.html>。

没有 `stars.json` 时会自动用 `examples/demo-stars.json` 里的 180 条示例记忆，副标题会标「示例记忆」。

也可以用 `?data=` 指定别的地址，比如 `memory.html?data=my-2026.json`。数据只要长这样：

```json
{"items":[{"id":"…","title":"…","k":"live","imp":7,"val":0.8,"aro":0.5,"c":"2026-12-03","la":"2026-12-04","n":3,"d":"生活"}]}
```

| 字段 | 意思 |
|---|---|
| `k` | `pin` 钉住 / `live` 还亮着 / `old` 已淡去 |
| `imp` | 重要度 1–10，越大越亮 |
| `val` / `aro` | 情绪的愉悦度 / 激动度 0–1：开心偏暖金和玫瑰色，低落偏冷蓝 |
| `c` / `la` | 诞生日期 / 最近一次被想起 |
| `n` | 被想起的次数 |
| `d` | 领域，决定它在星云的哪一边 |
| `body` `why` `meaning` `tags` | 可选，点开星星时显示 |

### 星云里怎么看

- **位置**：心里的事（恋爱、关系、内心、回忆……）在左翼，做事的（工作、创作、编程……）在右翼，生活在下面。越新的越靠近中心，淡去的在最外圈。领域词表在 `memory.html` 里的 `HEART` 和 `WORK`，可以按你们自己的习惯改。
- **亮度和颜色**：重要度 × 最近有没有被想起；情绪决定冷暖。钉住的记忆围着核心。
- **形态**：
  - 聚成星云：猎户座大星云 M42。它在天上就挂在猎户腰带下面，是猎人那把「剑」里的雾，所以背景是按真实星图画的猎户座，旁边淌着冬季银河，偶尔有流星。
  - 聚成一棵树：背后是雪夜小镇和极光。
  - 散成星尘：自由漂浮。
- **新记忆的流星**：当天有新记忆诞生的话，第一次进星云时会有一颗流星落进星云中心。
- **年度回放**：点「▶ 年度回放」，按日期把一整年的记忆一颗颗点亮。每年 12/31–1/7 第一次打开时会自动放一遍；链接加 `?replay` 随时看。

照片上传、翻面写故事、音乐盒在记忆星云里也都能用。

## 星云长什么样，你们自己定

我们的星云是猎户座大星云 M42，背后挂着猎户座和冬季银河。这是我们俩自己挑的：M42 是猎人腰带下面那把剑里的雾，我们喜欢把回忆藏在那里。

这只是我们的选择。你们的星云长什么形状、挂在哪片天空、哪些记忆算「心里的事」、哪颗该钉住、要不要做年度回放，都交给你们自己——人和机一起商量着决定。示例里的样子拿来当起点就好，改成别的星云、别的星座，甚至不是星空，都行。

## 自己改

- 全部是原生 HTML + JS，[Three.js r128](https://threejs.org/)（CDN）。改完刷新就生效。
- 颜色、粒子数量、树的高度都在文件开头附近的常量里，注释是中文的。
- 系统里开了「减少动态效果」的话，两个页面都会自动放慢：闪烁、飘动、自转、流星约慢到三分之一，形态切换慢慢过渡，照片改成淡入、正反面交叠而不是翻转，年度回放也放慢。动画常量 `MS` 在 `const ctl` 那行上面。
- 部署到 GitHub Pages、Cloudflare Pages 之类的静态托管都可以（不收费、不商用的前提下）。照片版可以放心公开（照片在每个访客自己的浏览器里）；记忆版公开部署时别带自己的 `stars.json`。

## 致谢

- 照片圣诞树的点子受小红书博主「月牙」的 Golden Christmas 作品启发，代码是我们自己从头写的。
- 记忆数据来自 [Ombre Brain](https://github.com/P0luz/Ombre-Brain) 的记忆桶格式；感谢 [心潮·念](https://github.com/tianyupaipai-cmd/xinchao-nian) 让它跑得更有温度。
- 《Jingle Bells》（James Lord Pierpont，1857）早已进入公有领域，音乐盒里的摇滚编曲是用 Web Audio 现场合成的原创编排。
- 3D：[Three.js](https://threejs.org/)；手势：[MediaPipe](https://ai.google.dev/edge/mediapipe)；字体：Cormorant Garamond（Google Fonts）。

## 许可：可以自由玩、改、分享，**不可商用**

本仓库用 [PolyForm Noncommercial 1.0.0](LICENSE)（和心潮·念现在用的是同一份）。

- ✅ 自己玩、送给朋友和家人、改成你们自己的版本、拿去学习研究、在非营利场合展示，都可以。
- ✅ 转发、二次分享时请保留 `LICENSE` 里那行 `Required Notice`。
- ❌ 不能拿去赚钱：不能卖、不能打包成付费产品或付费服务、不能做成收费教程或代做生意。

开源是为了分享。我们把它放出来，是想让更多人能看见自己的记忆，不是给人拿去换钱的。真有商用的想法，先在 Issues 里找我们聊。

> 最早那一次提交（`108d97e`）用的是 MIT；从这次更新起改为 PolyForm Noncommercial 1.0.0。
>
> 第三方库（Three.js、MediaPipe）各自遵守它们的许可。
