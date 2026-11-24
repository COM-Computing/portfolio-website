"""Capture Lonsdale detail pages: product detail (spec grid + variations) + bodybuilding gallery detail (with CTA)."""
from playwright.sync_api import sync_playwright
import os

OUT_DIR = r"C:\Users\Corey\Workspace\corey-portfolio\public\assets\projects\lonsdale"
os.makedirs(OUT_DIR, exist_ok=True)

# Pages to capture and what's interesting about each
TARGETS = [
    {
        "name": "astro-product-detail",
        "url": "https://londsdale.vercel.app/van-sales/citroen-relay-luton-body-van-inc-tail-lift-13-4ft-335l3-blue2-2hdi-140ps-euro-6-/",
        # capture below the fold to show spec grid + variations
        "clip": {"x": 0, "y": 0, "width": 1440, "height": 1800},
        "full_page": False,
        "scroll_to": 0,
    },
    {
        "name": "astro-bodybuilding-detail",
        "url": "https://londsdale.vercel.app/galleries/contour/",
        "clip": {"x": 0, "y": 0, "width": 1440, "height": 1800},
        "full_page": False,
        "scroll_to": 0,
    },
]

VIEWPORT = {"width": 1440, "height": 900}


def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        ctx = browser.new_context(viewport=VIEWPORT, device_scale_factor=1)
        for t in TARGETS:
            out = os.path.join(OUT_DIR, f"{t['name']}.jpg")
            print(f"[+] {t['name']}: {t['url']}")
            page = ctx.new_page()
            page.goto(t["url"], wait_until="networkidle", timeout=45000)
            page.wait_for_timeout(2500)
            page.evaluate("window.scrollTo(0, %d)" % t.get("scroll_to", 0))
            page.wait_for_timeout(800)
            page.screenshot(path=out, type="jpeg", quality=88, clip=t["clip"])
            print(f"    saved {out} ({os.path.getsize(out)/1024:.1f} KB)")
            page.close()
        browser.close()


if __name__ == "__main__":
    main()
