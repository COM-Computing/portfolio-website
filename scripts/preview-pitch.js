// Snap a hero + a section of the saddle-central-pitch site so we can see
// what it looks like before sending. Serves the built /dist via file://.

const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const url = 'http://localhost:5193/';
  const out = path.resolve(__dirname, '..', '.tmp', 'pitch');
  fs.mkdirSync(out, { recursive: true });

  const browser = await chromium.launch({ headless: true });
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await ctx.newPage();
  await page.goto(url, { waitUntil: 'networkidle', timeout: 30000 });
  await page.waitForTimeout(1500);

  await page.screenshot({ path: path.join(out, 'hero.jpg'), type: 'jpeg', quality: 88 });
  console.log('hero captured');

  await page.evaluate(() => document.querySelector('#audit')?.scrollIntoView());
  await page.waitForTimeout(800);
  await page.screenshot({ path: path.join(out, 'audit.jpg'), type: 'jpeg', quality: 88 });
  console.log('audit captured');

  await page.evaluate(() => document.querySelector('#proof')?.scrollIntoView());
  await page.waitForTimeout(800);
  await page.screenshot({ path: path.join(out, 'proof.jpg'), type: 'jpeg', quality: 88 });
  console.log('proof captured');

  await page.evaluate(() => document.querySelector('#diff')?.scrollIntoView());
  await page.waitForTimeout(800);
  await page.screenshot({ path: path.join(out, 'diff.jpg'), type: 'jpeg', quality: 88 });
  console.log('diff captured');

  await browser.close();
})().catch((e) => { console.error(e); process.exit(1); });
