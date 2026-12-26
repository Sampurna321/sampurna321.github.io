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

## The pattern for every field

| Step | What the student does | Contents |
| --- | --- | --- |
| 1. Read | Understands the work | A two-part story and 7 or more key ideas per day |
| 2. Words | Learns the vocabulary | Word list and flashcards |
| 3. Practice | Uses the ideas | At least 20 questions per day, work situations first, then words. Answer and reason after each one |
| 4. Mock exam | Checks readiness | 10 exams with 36 different questions each. Theory and practical parts, and the pass mark of the real exam |

There are 14 days. Everything is open from the start, wrong answers are saved in Review and come back on later days, and they link back to the reading. For a new field, copy `app.js`, `style.css`, `furigana.py`, `readings.txt`, `sw.js`, `test.js` and `verify.py` from a course, write a new `site.js`, `index.html`, `manifest.json`, `build.py` and content, and run both tests.

## Add a new field

1. In `index.html`, copy one `<article class="line ...">` block and change:
   - both `href`s: address of the new course, and the same address with `#exams`
   - `data-store`: the localStorage key the course saves its progress in
   - picture, line letter, Japanese name with furigana, English name and description
2. In `style.css`, add colours for the new class next to `.green` and `.blue`.
3. The course must have 14 lessons and save `done` as `{ "0": true }` with `v: 2`. The easiest way is to use the same `app.js` as the other courses. Otherwise update `showProgress` in `app.js`.
4. Update the counts in `verify.py` and run it.

Progress shows only when the home page is on the same domain as the courses (`sampurna321.github.io`). It cannot show on localhost.
