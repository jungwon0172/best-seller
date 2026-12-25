// 공유 이미지와 512 아이콘: node build/og.js (playwright 필요)
const { chromium } = require(process.env.PLAYWRIGHT || "playwright"), fs = require("fs"), path = require("path");
(async () => {
  const R = path.join(__dirname, ".."), out = path.join(R, "og"); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ executablePath: process.env.CHROME || undefined }), p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  const L = JSON.parse(fs.readFileSync(path.join(__dirname, "og.json")));
  for (const [i, [f, t, s]] of L.entries()) {
    await p.setContent(`<html lang="ko"><link href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@700&display=swap" rel="stylesheet"><style>body{margin:0;width:1200px;height:630px;box-sizing:border-box;padding:80px 90px;background:#F2ECDE;border-top:22px solid #B5341F;color:#16130F;font:700 68px/1.35 "Noto Serif KR";word-break:keep-all;display:flex;flex-direction:column;justify-content:space-between}small{font-size:32px;color:#B5341F}footer{font-size:34px}</style><body><div><small>${s}</small><br>${t}</div><footer>북타임</footer></body></html>`, { waitUntil: i ? "load" : "networkidle" });
    await p.evaluate(() => document.fonts.ready); await p.screenshot({ path: path.join(out, f + ".jpg"), type: "jpeg", quality: 80 });
  }
  await p.setViewportSize({ width: 512, height: 512 });
  await p.setContent(`<style>body{margin:0}img{width:512px;height:512px}</style><img src="data:image/png;base64,${fs.readFileSync(path.join(R, "icon-192.png")).toString("base64")}">`); await p.screenshot({ path: path.join(R, "icon-512.png") });
  await b.close();
})();
