// Renders every poster in src/<brand>/*.html to export/<brand>/<name>.png
// at 2160x2700 (4:5, 2x of the 1080x1350 feed spec) plus a contact sheet.
// Afterwards run: python3 to-jpg.py  (converts to high-quality JPG for upload)
// Usage: node render.js            (all)
//        node render.js gemis/01   (only matching files)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = __dirname, SRC = path.join(ROOT, 'src'), OUT = path.join(ROOT, 'export');
const BRANDS = ['gemis', 'managem', 'gemis-tech', 'studio'];
const EXTRA = ['banners']; // non-4:5 formats; size from <meta name="size" content="WxH">
const filter = process.argv[2] || '';

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  page.on('console', m => m.type() === 'error' && console.log('  console:', m.text()));
  page.on('pageerror', e => console.log('  pageerror:', e.message));
  const done = [];
  for (const b of [...BRANDS, ...EXTRA]) {
    const dir = path.join(SRC, b);
    if (!fs.existsSync(dir)) continue;
    for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.html')).sort()) {
      const id = `${b}/${f.replace('.html', '')}`;
      if (filter && !id.includes(filter)) continue;
      const m = fs.readFileSync(path.join(dir, f), 'utf8').match(/name="size" content="(\d+)x(\d+)"/);
      const W = m ? +m[1] : 1080, Ht = m ? +m[2] : 1350;
      await page.setViewportSize({ width: W, height: Ht });
      await page.goto('file://' + path.join(dir, f));
      await page.waitForFunction(() => window.__done === true, null, { timeout: 20000 });
      await page.waitForTimeout(150);
      fs.mkdirSync(path.join(OUT, b), { recursive: true });
      const out = path.join(OUT, b, f.replace('.html', '.png'));
      await page.screenshot({ path: out, clip: { x: 0, y: 0, width: W, height: Ht } });
      const t = await page.title();
      console.log('ok', id, t.startsWith('ERR') ? t : '');
      done.push(path.relative(OUT, out));
    }
  }
  if (!filter) {
    // contact sheet: 4 rows (brands) x 3
    const cells = BRANDS.map(b => [1, 2, 3].map(i => {
      const p = fs.readdirSync(path.join(OUT, b)).filter(f => f.startsWith('0' + i))[0];
      return p ? `${b}/${p}` : '';
    }));
    const html = `<html><body style="margin:0;background:#e9e6e1;font:600 22px Inter,sans-serif;padding:40px">
      ${cells.map((row, r) => `<div style="margin:0 0 10px;letter-spacing:.2em;text-transform:uppercase;color:#333">${BRANDS[r]}</div>
      <div style="display:flex;gap:24px;margin-bottom:40px">${row.map(c => `<img src="file://${OUT}/${c}" style="width:540px;height:675px;box-shadow:0 6px 20px rgba(0,0,0,.18)">`).join('')}</div>`).join('')}
    </body></html>`;
    await page.setViewportSize({ width: 1750, height: 3200 });
    await page.setContent(html); await page.waitForTimeout(800);
    await page.screenshot({ path: path.join(OUT, 'contact-sheet.png'), fullPage: true });
    await page.setViewportSize({ width: 1080, height: 1350 });
  }
  await browser.close();
})();
