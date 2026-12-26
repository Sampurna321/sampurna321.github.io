"""Checks the home page in a real browser. Usage: python verify.py [url] [screenshot folder]
Default url: http://localhost:8321/ (start python -m http.server 8321 first)."""
import json, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8321/"
shots = Path(sys.argv[2]) if len(sys.argv) > 2 else None

def shot(page, name):
    if shots:
        page.screenshot(path=str(shots / f"{name}.png"), full_page=True)

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    page = b.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    for w, h in ((1280, 860), (820, 1100), (390, 844), (320, 640)):
        page.set_viewport_size(dict(width=w, height=h))
        page.goto(url)
        page.wait_for_timeout(500)
        wide = page.evaluate("document.documentElement.scrollWidth - innerWidth")
        assert wide <= 0, f"sideways scroll at {w}px: {wide}"
        shot(page, f"home-{w}")
    small = page.evaluate("[...document.querySelectorAll('a:not(.skip),button')].filter(e=>e.offsetParent&&e.getBoundingClientRect().height<42).map(e=>e.innerText)")
    assert not small, small

    # Start text with no progress, then both storage formats
    go = page.locator(".go")
    assert go.all_inner_texts() == ["Start Day 1"] * 2
    def store(yado, soko):
        page.evaluate("([a,b])=>{localStorage.setItem('yado1-v1',a);localStorage.setItem('soko-warehouse-v1',b)}",
                      [json.dumps(dict(done=yado)), json.dumps(dict(done=soko, v=2))])
        page.reload()
        return go.all_inner_texts()
    assert store(3, {"0": True, "2": True}) == ["Continue Day 4", "Continue Day 2"]
    page.set_viewport_size(dict(width=1280, height=860)); page.wait_for_timeout(500); shot(page, "progress")
    assert page.locator(".go").nth(0).get_attribute("href").endswith("#day-4")
    assert store(15, {str(i): True for i in range(14)}) == ["Open lessons"] * 2
    # Before version 2, days 13 and 14 of the warehouse course were exams
    page.evaluate("localStorage.setItem('soko-warehouse-v1',JSON.stringify({done:{0:true,12:true,13:true},step:{}}))"); page.reload()
    assert page.locator(".days").all_inner_texts()[1] == "1 of 14 lessons done"
    page.evaluate("localStorage.setItem('yado1-v1','broken')"); page.reload()
    assert go.all_inner_texts()[0] == "Start Day 1"

    # Choices survive a reload
    page.click("#ruby"); page.click("#tab-japan"); page.reload()
    assert page.get_attribute("#ruby", "aria-pressed") == "false"
    assert page.locator("#japan").is_visible() and not page.locator("#abroad").is_visible()
    page.wait_for_timeout(300); shot(page, "japan-noruby")
    page.focus("#tab-japan"); page.keyboard.press("ArrowRight")
    assert page.locator("#abroad").is_visible()

    # Dark mode follows the device; a choice is remembered
    theme = lambda: page.evaluate("document.documentElement.dataset.theme")
    page.emulate_media(color_scheme="dark"); page.reload(); assert theme() == "dark"
    page.set_viewport_size(dict(width=390, height=844)); page.wait_for_timeout(300); shot(page, "dark")
    page.click("#theme"); page.reload(); assert theme() == "light"
    page.emulate_media(color_scheme="light"); page.click("#theme"); assert theme() == "dark"
    page.click("#theme"); page.set_viewport_size(dict(width=1280, height=860))

    # Without JavaScript everything can still be read
    q = b.new_context(java_script_enabled=False).new_page(); q.goto(url)
    assert q.locator("#japan").is_visible() and q.locator("#abroad").is_visible()

    # Course links open
    # On the live domain the courses share this storage, so remove the test data first
    page.evaluate("localStorage.clear()")
    for link in page.eval_on_selector_all(".ways a", "x=>x.map(a=>a.href)"):
        page.goto("about:blank"); r = page.goto(link); assert r.ok, link; print("opens", link, page.title())
    assert not errors, errors
    b.close()
print("All checks passed")
