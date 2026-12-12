from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as pw:
    browser = pw.chromium.launch(channel="chrome")
    page = browser.new_page(viewport={"width": 1280, "height": 820})
    page.goto(Path("index.html").resolve().as_uri())
    assert page.locator("article").count() == 5
    page.screenshot(path="preview.png", full_page=True)
    page.click("#add")
    for field, value in dict(client="Demo", task="New website", fee="777", due="2030-01-10").items():
        page.fill(f"[name={field}]", value)
    page.click("form .primary")
    page.fill("[type=search]", "website")
    assert page.locator("article").count() == 1
    page.select_option("article select", index=2)
    page.reload()
    assert "New website" in page.locator("section").last.inner_text()
    page.set_viewport_size({"width": 375, "height": 800})
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    page.locator("article").filter(has_text="New website").locator("button").click()
    page.on("dialog", lambda dialog: dialog.accept())
    page.click("#remove")
    assert page.locator("article").count() == 5
    browser.close()
