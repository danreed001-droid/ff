# Portfolio build tools

Not published: GitHub Pages (Jekyll) skips folders that start with `_`.
Run everything from the repo root. The site lives in `portfolio/`.

| Script | What it does |
|---|---|
| `python3 -I _tools/build_online.py` | Rebuilds `portfolio/online.html` (online marketing version) from `portfolio/index.html` (paid search version). Run after every edit to index.html. |
| `python3 -I _tools/build_analyst.py` | Rebuilds `portfolio/analyst.html` (business analyst / BI / reporting version: dashboards first, analyst-focused fit cards and skills). Run after every edit to index.html. |
| `python3 -I _tools/ngram/gen.py` | Regenerates the sample data in `portfolio/demos/ngram-trends.html` from `ngram/src.html`. |
| `node _tools/rec_*.js` | Records clips into `portfolio/clips/NAME.mp4` + `.jpg` (Playwright screencast + ffmpeg). `rec.js` holds `record(name, file, opts, script)`; file is relative to `portfolio/demos/` (use `../work/x.html` for work pages). |
| `node _tools/check.js` | Desktop and mobile check: console errors and horizontal overflow. |
| `node _tools/look6.js` | Screenshots, showreel motion, and a check for external links. |

Showreel clips (`portfolio/reel/`) are 640px copies:
`ffmpeg -i portfolio/clips/X.mp4 -vf "scale=640:-2,format=yuv420p" -c:v libx264 -preset slow -crf 30 -movflags +faststart -an portfolio/reel/X.mp4`, poster copied from `clips/X.jpg`.

Bump the cache name in `portfolio/sw.js` on every release.

## Rules for every update
- Sample or made-up data only. No employer names: sites are Site A / Site B / Site C.
- No links to code, GitHub or claude.ai from the site. Show designs, screenshots and clips.
- No private contact details, prospect names, prices from internal plans, sheet IDs or domains.
