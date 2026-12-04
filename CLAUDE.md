# CLAUDE.md · Stardust Memory 项目约定

给在这个仓库里干活的 AI 助手看的。这是公开仓库，下面每一条也都是公开的。

## 这是什么

两个单文件 HTML 小玩意，打开就能玩，不需要构建：

- `photo.html`：照片圣诞树（手势版）。照片只存在浏览器 IndexedDB，不上传。
- `memory.html`：记忆星云，读 `stars.json`（由 `tools/ob2stars.py` 从 Ombre Brain 记忆库导出）。没有数据时用 `examples/demo-stars.json`。
- `index.html`：入口页。

本地预览：`python3 -m http.server 8000`，再打开 http://localhost:8000 。

## 命名（统一用这些，别自创）

- 记忆星云 / Memory Nebula
- 照片圣诞树 · 手势版 / Photo Tree (gesture)
- 项目名：Stardust Memory

## 硬规矩

1. **不放任何私人内容**：不提交真实的 `stars.json`、真实记忆原文、真实照片、个人截图、真实姓名或账号信息。示例数据只用 `examples/` 里的虚构内容。`.gitignore` 已经忽略 `stars.json`，不要改掉这条。
2. **保持单文件、零构建**：不引入 npm、打包工具或框架。外部依赖只允许现在已在用的公共 CDN（如 MediaPipe）。`tools/` 里的脚本只用 Python 标准库，且对记忆库**只读**。
3. **不加追踪**：不加统计、埋点、广告或任何把用户数据发出去的代码。摄像头画面只在本地识别。
4. **音乐只用现场合成**：不放有版权的歌曲、歌词或音频文件。
5. **照顾「减弱动态效果」**：`prefers-reduced-motion` 时换成柔和的淡入、慢速，**不要直接把动画全关掉**。
6. **许可**：PolyForm Noncommercial 1.0.0，不可商用。不要改许可证，也不要加和它冲突的说明。
7. **中英文 README 同步**：改了 `README.md` 的内容，`README.en.md` 也要对应更新。

## 怎么交活

- 在自己的分支上改，开 PR 或写清楚改了什么，**不要直接推 `main`**。
- 动了视觉或交互，说明在哪个页面、怎么看到效果；能截图就附截图。
- 只是建议、没把握的改动，先列出来等维护者决定，别顺手全改。
- 提交说明用中文，简短直白。
