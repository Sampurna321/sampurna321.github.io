# Machi · home page for the 特定技能1号 practice sites

Students choose a field here and open that course. Each course is its own website with its own folder and GitHub repository.

| Site | Folder | Repository |
| --- | --- | --- |
| Home (Machi) | `ホーム` | `sampurna321.github.io` |
| Accommodation (Yado) | `宿泊/1号` | `ssw-accommodation` |
| Warehouse (Sōko) | `倉庫/1号` | `ssw-warehouse` |

## Run and test

```
python -m http.server 8321
python verify.py
```

Open http://localhost:8321/. No build step. `verify.py` needs Playwright and Chrome.

## Add a new field

1. In `index.html`, copy one `<a class="field ...">` block and change:
   - `href`: address of the new course
   - `data-store`: the localStorage key the course saves its progress in
   - `data-days`: number of days in the course
   - picture, Japanese name with furigana, English name and description
2. In `style.css`, add colours for the new class next to `.accommodation` and `.warehouse`.
3. The course must save `done` as a number of finished days or as `{ "0": true }`. Otherwise update `showProgress` in `app.js`.
4. Update the counts in `verify.py` and run it.

Progress shows only when the home page is on the same domain as the courses (`sampurna321.github.io`). It cannot show on localhost.
