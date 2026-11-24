// One-off recon: capture hero + product + category screenshots from
// saddlecentral.co.uk for a takeover proposal. Mirrors the lonsdale/mcu
// capture pattern but writes to .tmp/saddlecentral/ (not for production).

const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const OUT = path.resolve(__dirname, '..', '.tmp', 'saddlecentral');
fs.mkdirSync(OUT, { recursive: true });

const PAGES = [
  ['home',     'https://saddlecentral.co.uk/'],
  ['category', 'https://saddlecentral.co.uk/product-category/horse-saddles/'],
  ['product',  'https://saddlecentral.co.uk/product/wintec-500/'],
  ['about',    'https://saddlecentral.co.uk/about-us/'],
  ['contact',  'https://saddlecentral.co.uk/contact-us/'],
];

(async () => {
  const browser = await chromium.launch({ headless: true });
  const ctx = await browser.newContext({
    viewport: { width: 1440, height: 900 },
    userAgent:
      'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
  });
  const page = await ctx.newPage();

  for (const [slug, url] of PAGES) {
    console.log(`→ ${slug}: ${url}`);
    try {
      await page.goto(url, { waitUntil: 'networkidle', timeout: 30000 });
    } catch {
      try { await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 30000 }); } catch (e) { console.log(`  FAIL ${e.message}`); continue; }
    }
    // hide cookie/promo overlays
    try {
      await page.addStyleTag({
        content: `[id*=cookie], [class*=cookie], [class*=popmake], #PopupMaker-*, .pum-overlay { display:none !important }`,
      });
    } catch {}
    await page.waitForTimeout(1500);
    const file = path.join(OUT, `${slug}.jpg`);
    await page.screenshot({ path: file, type: 'jpeg', quality: 85 });
    console.log(`  saved ${path.basename(file)}`);
  }

  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
