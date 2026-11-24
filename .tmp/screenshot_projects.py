"""Capture landscape screenshots of Corey's live projects for PPH portfolio upload."""
from playwright.sync_api import sync_playwright
import os
import sys

OUT_DIR = r"C:\Users\Corey\Workspace\corey-portfolio\.tmp\portfolio-screenshots"
os.makedirs(OUT_DIR, exist_ok=True)

PROJECTS = [
    ("mooncake", "https://getmooncake.com"),
    ("cariadletters", "https://cariadletters.com"),
    ("whatisyourconcern", "https://whatisyourconcern.com"),
    ("promptmysite", "https://promptmysite.com"),
    ("rugbyunlocked", "https://rugbyunlocked.com"),
    ("futureproofsolutions", "https://futureproofsolutions.im"),
    ("fixedandshipped", "https://fixedandshipped.com"),
    ("removeclaudewhitespace", "https://removeclaudewhitespace.com"),
]

VIEWPORT = {"width": 1280, "height": 800}


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else None
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(viewport=VIEWPORT, device_scale_factor=1)
        for name, url in PROJECTS:
            if only and name != only:
                continue
            out = os.path.join(OUT_DIR, f"{name}.jpg")
            print(f"[+] {name}: {url}")
            page = ctx.new_page()
            try:
                page.goto(url, wait_until="networkidle", timeout=45000)
            except Exception as e:
                print(f"    networkidle timeout/error ({e}); falling back to domcontentloaded")
                try:
                    page.goto(url, wait_until="domcontentloaded", timeout=30000)
                except Exception as e2:
                    print(f"    !! FAILED to load {url}: {e2}")
                    page.close()
                    continue
            # Give SPAs a moment to render and animations to settle
            page.wait_for_timeout(3500)
            try:
                page.screenshot(path=out, type="jpeg", quality=85, full_page=False, clip={"x": 0, "y": 0, "width": 1280, "height": 800})
                size_kb = os.path.getsize(out) / 1024
                print(f"    saved {out} ({size_kb:.1f} KB)")
            except Exception as e:
                print(f"    !! screenshot failed: {e}")
            page.close()
        browser.close()


if __name__ == "__main__":
    main()
