# Stardust Memory ✦

[中文](README.md) · **English**

Hang your photos on a particle Christmas tree, or light up the memories you share with your AI as a nebula.

Two ways to play. Each one is a single HTML file: open it and it runs. No build step, and nothing gets uploaded.

> The interface text is in Chinese. Everything works the same for everyone, and the button names are listed below.

| | Photo Tree · gesture edition `photo.html` | Memory Nebula `memory.html` |
|---|---|---|
| For | Anyone who wants to hang this year's photos on a tree | People using [Ombre Brain](https://github.com/P0luz/Ombre-Brain) (or the version built into [心潮·念 Xinchao-Nian](https://github.com/tianyupaipai-cmd/xinchao-nian)) |
| What's in it | Your own photos; tap one to flip it over and write its story | Each memory is a star |
| Interaction | Drag and zoom; on a computer, turn on the camera and use hand gestures | Tap a star to read that memory; year-in-review replay |
| Backdrop | Snowy little town + aurora | Tree: snowy town + aurora. Nebula: Orion + the winter Milky Way + meteors |
| Music | Rock-style Jingle Bells (synthesized live) | Music-box melody (synthesized live) |

## Quick start

```bash
git clone https://github.com/yukilain007/stardust-memory.git
cd stardust-memory
python3 -m http.server 8000
```

Then open <http://localhost:8000> in your browser.

> Why a local server? Browsers won't let a page opened from `file://` read `stars.json` or use the camera. `localhost` and HTTPS sites both work.

Or just play online: <https://yukilain007.github.io/stardust-memory/>

## Photo Tree · gesture edition

- **「＋ 上传照片」 (Upload photos)** hangs photos on the tree (up to 36). They're stored only in this device's browser (IndexedDB).
- Tap a photo to enlarge it, tap again to flip it and write a title and the story behind it. It saves automatically, on this device only.
- **「聚成一棵树 / 散成星尘」 (Gather into a tree / Scatter into stardust)** switches the shape. **「♪ 音乐盒」 (Music box)** plays a live-synthesized rock Jingle Bells; you can swap in your own music under **「管理照片」 (Manage photos)**.
- Add `?to=Name` to the link and the title will read "for Name". Nice for sending to a friend.

### Gestures (computer + camera)

Click **「✋ 手势」 (Gestures)** in the bottom-right corner and allow the camera. A small mirrored preview appears in the corner:

| Gesture | What it does |
|---|---|
| 🖐 Open hand | Scatter into stardust; if a photo is open, closes it |
| ✊ Fist | Gather into a tree |
| 👋 Move an open hand or fist left/right | Spin the tree |
| ☝ Index finger | A cursor appears; the photo you point at lights up |
| 🤏 Pinch | Open the photo you're pointing at; pinch again to flip it |

Hand tracking uses Google's [MediaPipe Hand Landmarker](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker). The code and model load from a public CDN, and **the camera feed is processed only on your computer. Nothing is uploaded.** It works best with your hand about half an arm's length from the camera, in good light.

## Memory Nebula (for Ombre Brain)

### 1. Export your memories

```bash
python3 tools/ob2stars.py /path/to/buckets -o stars.json
```

`/path/to/buckets` is Ombre Brain's memory folder, the one containing `permanent/`, `dynamic/` and `archive/`. If you run it in Docker, it's the host folder mounted to `/app/buckets` in your compose file.

- By default only the "look" of each star is exported: title, date, importance, mood, domain, and how many times it's been recalled.
- `--with-text` also exports the body, the "why I remember this" note, and tags, so you can read them when you tap a star.
- The script is read-only and never changes your memory files. Python standard library only.

> ⚠️ A `stars.json` made with `--with-text` contains your memories word for word. Keep it on your own computer. **Don't put it on a public website or commit it to git** (`stars.json` is already in `.gitignore`).

### 2. Open it

Put `stars.json` next to `memory.html` and open <http://localhost:8000/memory.html>.

Without a `stars.json`, it falls back to the 180 sample memories in `examples/demo-stars.json`, and the subtitle says 「示例记忆」 (sample memories).

You can point it at another file with `?data=`, e.g. `memory.html?data=my-2026.json`. The data just needs to look like this:

```json
{"items":[{"id":"…","title":"…","k":"live","imp":7,"val":0.8,"aro":0.5,"c":"2026-12-03","la":"2026-12-04","n":3,"d":"生活"}]}
```

| Field | Meaning |
|---|---|
| `k` | `pin` pinned / `live` still glowing / `old` faded |
| `imp` | Importance 1–10; higher is brighter |
| `val` / `aro` | Mood valence / arousal, 0–1: happy leans warm gold and rose, low leans cool blue |
| `c` / `la` | Date created / last recalled |
| `n` | Times recalled |
| `d` | Domain; decides which side of the nebula it sits on |
| `body` `why` `meaning` `tags` | Optional; shown when you open a star |

### Reading the nebula

- **Position**: matters of the heart (love, relationships, inner life, memories…) sit on the left wing; doing things (work, making, coding…) on the right; daily life below. Newer memories sit closer to the center, faded ones on the outer rim. The domain word lists are `HEART` and `WORK` in `memory.html`; change them to fit how the two of you talk. The sample data uses Chinese domain names.
- **Brightness and color**: importance × whether it's been recalled lately; mood sets warm or cool. Pinned memories orbit the core.
- **Shapes**:
  - Nebula: the Orion Nebula, M42. In the real sky it hangs just below Orion's Belt, the haze in the hunter's sword, so the backdrop is Orion drawn from a real star chart, with the winter Milky Way flowing past and the occasional meteor.
  - Tree: a snowy little town and aurora behind it.
  - Stardust: free-floating.
- **New-memory meteor**: if a new memory was born today, the first time you open the nebula a meteor falls into its center.
- **Year-in-review**: tap **「▶ 年度回放」 (Year replay)** to light up a whole year of memories one by one, in date order. It plays once automatically the first time you open it between Dec 31 and Jan 7; add `?replay` to the link to watch it any time.

Photo upload, flip-side stories and the music box all work in the Memory Nebula too.

## What your nebula looks like is up to you

Ours is the Orion Nebula, M42, with Orion and the winter Milky Way behind it. That's what the two of us picked: M42 is the haze in the sword below the hunter's belt, and we like keeping our memories there.

That's just our choice. What shape your nebula takes, which sky it hangs in, which memories count as "matters of the heart", which ones get pinned, whether you want a year-in-review at all: all of that is yours to decide, human and AI together. Use the sample as a starting point. Change it to another nebula, another constellation, or something that isn't a starry sky at all.

## Make it your own

- Plain HTML + JS with [Three.js r128](https://threejs.org/) from a CDN. Edit, refresh, done.
- Colors, particle counts and tree height are constants near the top of each file (comments are in Chinese).
- If "reduce motion" is turned on in the system settings, both pages slow down on their own: twinkling, drifting, auto-rotation and meteors run at about a third of the speed, shape changes ease over more slowly, photos fade in and cross-fade to the back instead of flipping, and the yearly replay plays slower. The speed factor `MS` sits just above the `const ctl` line.
- Any static host works: GitHub Pages, Cloudflare Pages and so on (as long as it's free and non-commercial). The photo edition is safe to publish (photos stay in each visitor's own browser); if you publish the memory edition, leave your own `stars.json` out.

## Credits

- The photo tree idea was inspired by the Golden Christmas piece by Xiaohongshu creator 「月牙」 (Yueya). Our code was written from scratch.
- Memory data follows [Ombre Brain](https://github.com/P0luz/Ombre-Brain)'s bucket format; thanks to [心潮·念 Xinchao-Nian](https://github.com/tianyupaipai-cmd/xinchao-nian) for making it run with more warmth.
- "Jingle Bells" (James Lord Pierpont, 1857) has long been in the public domain. The rock arrangement in the music box is our own, synthesized live with Web Audio.
- 3D: [Three.js](https://threejs.org/); gestures: [MediaPipe](https://ai.google.dev/edge/mediapipe); font: Cormorant Garamond (Google Fonts).

## License: free to play, modify and share, **not for commercial use**

This repo is licensed under [PolyForm Noncommercial 1.0.0](LICENSE) (the same license Xinchao-Nian uses now).

- ✅ Play with it yourself, give it to friends and family, make your own version, study it, show it in non-profit settings.
- ✅ When you share or redistribute it, keep the `Required Notice` line from `LICENSE`.
- ❌ Don't use it to make money: no selling it, no bundling it into a paid product or service, no paid tutorials or made-to-order business.

We open-sourced this to share it. We put it out so more people could see their own memories, not so someone could turn it into cash. If you really have a commercial idea, come talk to us in Issues first.

> The very first commit (`108d97e`) was MIT; from the next update on, the license is PolyForm Noncommercial 1.0.0.
>
> Third-party libraries (Three.js, MediaPipe) follow their own licenses.

> The Chinese [README](README.md) is the original. If the two ever differ, it wins, except for the license terms, where [LICENSE](LICENSE) is what counts.
