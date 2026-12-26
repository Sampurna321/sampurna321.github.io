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
// Both save finished lessons as { dayIndex: true }. Before version 2, Yado saved a
// number, and Soko used days 13 and 14 for an exam, so those two are not lessons.
function showProgress() {
  document.querySelectorAll(".line").forEach((line) => {
    const { done, v } = read(line.dataset.store);
    const days = Array.from({ length: 14 }, (_, i) =>
      typeof done === "number" ? i < done : Boolean(done?.[i]) && (v === 2 || i < 12),
    );
    const count = days.filter(Boolean).length;
    const next = days.indexOf(false) + 1;
    line.querySelectorAll(".stops li").forEach((stop, i) => {
      stop.className = days[i] ? "done" : count && i === next - 1 ? "next" : "";
    });
    line.querySelector(".days").textContent = count ? `${count} of 14 lessons done` : "14 lessons";
    const go = line.querySelector(".go");
    go.textContent = !count ? "Start Day 1" : next ? `Continue Day ${next}` : "Open lessons";
    go.hash = count && next ? "day-" + next : "";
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

// Dark mode follows the device until the student chooses. The courses use the same saved choice.
const dark = matchMedia("(prefers-color-scheme: dark)");
const root = document.documentElement;
function showTheme() {
  $("#theme").setAttribute("aria-pressed", root.dataset.theme === "dark");
  $("meta[name=theme-color]").content = root.dataset.theme === "dark" ? "#1a2127" : "#ffffff";
}
function paint() {
  let own = null;
  try {
    own = localStorage.getItem("machi-theme");
  } catch {}
  root.dataset.theme = own || (dark.matches ? "dark" : "light");
  showTheme();
}
$("#theme").hidden = false;
$("#theme").onclick = () => {
  root.dataset.theme = root.dataset.theme === "dark" ? "light" : "dark";
  try {
    if ((root.dataset.theme === "dark") === dark.matches) localStorage.removeItem("machi-theme");
    else localStorage.setItem("machi-theme", root.dataset.theme);
  } catch {}
  showTheme();
};
dark.addEventListener("change", paint);
addEventListener("storage", paint);
addEventListener("pageshow", paint);
paint();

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
