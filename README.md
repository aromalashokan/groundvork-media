# groundvork-media

Public media host for @groundvork Instagram posts. Metricool pulls images and videos from
`https://raw.githubusercontent.com/aromalashokan/groundvork-media/main/<path>`.

## Folders
- `YYYY-MM/` – published media, named `dayN-<slug>.png|mp4`.
- `toolkit/` – everything needed to make new posts in the house style.

## House style (approved by Groundvork, Dec 2026)
- Hand-made, colourful, NOT "AI-looking": paper grain overlay, rough.js hand-drawn marks
  (marker circles, highlighter swipes, underlines, strike-throughs, arrows, tick boxes),
  taped sticky notes, bricks from the logo.
- One bold background colour per post, rotating: orange #E8542A, mustard #F5B82E, teal #13756F,
  navy #1D2B53, pink #F7A8B8, charcoal #1A1714, cream #FBF5EA (+ mint #BFE3D0, sky #9CC9F2 accents).
- Headlines: Archivo 900, tight tracking. Handwritten notes: Caveat 700 / Kalam.
- Logo (`toolkit/logo.png`) always on a cream "sticker" with a piece of tape, bottom-left.
- 1080x1350 portrait. One idea per post, big hook, short text people actually read.
- Captions: human, first person, few emojis, no tick-mark lists, max 5 targeted hashtags,
  first line written for Instagram search ("Kerala business owners…"), end with a comment prompt.
  Never invent client stories or numbers.

## Toolkit
- `toolkit/posters.html` – template with 7 example posters (one per day); copy a block and change text.
- `toolkit/render.py` – renders each `#pN` block to PNG with Playwright.
- `npm i` in `toolkit/` (roughjs + @fontsource caveat, kalam, archivo).
- Reels: poster + slow zoom, 8 s, 1080x1920 (ffmpeg zoompan, pad with the poster's bg colour).

## Schedule
- Posters daily 6:00 PM IST; Reels Tue + Fri 11:00 AM IST. Metricool brand id 8568007.
- Growth plan: https://claude.ai/artifact/YTgtfNDFY1SL4ik5BZSJwa
