const $ = (s) => document.querySelector(s);
const PREFS = "machi-v1";

function read(key) {
  try {
    return JSON.parse(localStorage.getItem(key)) || {};
  } catch {
    return {};
  }
}
const prefs = read(PREFS);
function save() {
  try {
    localStorage.setItem(PREFS, JSON.stringify(prefs));
  } catch {
    // The page still works when the browser blocks storage.
  }
}

// Each course keeps its own progress. This page only reads it. Browsers share
// that data only between pages on the same domain (sampurna321.github.io).
// Yado saves "done" as a number. Soko saves it as { dayIndex: true }.
function showProgress() {
  document.querySelectorAll(".field").forEach((field) => {
    const total = Number(field.dataset.days);
    const { done } = read(field.dataset.store);
    const finished = (i) =>
      typeof done === "number" ? i < done : Boolean(done?.[i]);
    const days = Array.from({ length: total }, (_, i) => finished(i));
    const count = days.filter(Boolean).length;
    if (!count) return;
    field.querySelector(".days").innerHTML =
      `${count} of ${total} days done` +
      `<span class="bar"><span style="width:${(count / total) * 100}%"></span></span>`;
    field.querySelector(".go").textContent =
      count === total
        ? "Practise again"
        : `Continue Day ${days.indexOf(false) + 1}`;
  });
}
// pageshow also runs when a student comes back with the Back button.
addEventListener("pageshow", showProgress);

const ruby = $("#ruby");
function showRuby() {
  const on = prefs.ruby !== false;
  ruby.setAttribute("aria-pressed", on);
  document.body.classList.toggle("noruby", !on);
}
ruby.hidden = false;
ruby.onclick = () => {
  prefs.ruby = prefs.ruby === false;
  showRuby();
  save();
};
showRuby();

const tabs = [...document.querySelectorAll("[role=tab]")];
function choose(tab) {
  tabs.forEach((t) => {
    const on = t === tab;
    t.setAttribute("aria-selected", on);
    t.tabIndex = on ? 0 : -1;
    document.getElementById(t.getAttribute("aria-controls")).hidden = !on;
  });
}
tabs.forEach((tab, i) => {
  const panel = document.getElementById(tab.getAttribute("aria-controls"));
  panel.setAttribute("role", "tabpanel");
  tab.onclick = () => {
    choose(tab);
    prefs.route = panel.id;
    save();
  };
  tab.onkeydown = (e) => {
    if (e.key !== "ArrowLeft" && e.key !== "ArrowRight") return;
    const next = tabs[(i + 1) % tabs.length];
    next.focus();
    next.click();
  };
});
$(".switch").hidden = false;
$(".path").classList.add("tabs");
choose(tabs.find((t) => t.id === "tab-" + prefs.route) || tabs[0]);
