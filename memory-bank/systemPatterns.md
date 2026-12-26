# systemPatterns.md — How it is built

- **Structure:** `index.html`, `style.css`, `app.js` and SVG pictures
- **Data flow:** `app.js` reads `yado1-v1` and `soko-warehouse-v1` from localStorage. Its own settings are in `machi-v1`.
- **Patterns used:** each field is one `.line` block with a lesson link and an exam link. Content works without JavaScript.
