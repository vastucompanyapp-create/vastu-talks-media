import sys, pathlib
from playwright.sync_api import sync_playwright
LOGO = pathlib.Path(__file__).with_name('logo.svg.txt').read_text()
html, out, w, h = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': w, 'height': h})
    pg.goto('file://' + str(pathlib.Path(html).resolve()))
    pg.evaluate("l=>document.querySelectorAll('span').forEach(s=>{if(s.textContent==='LOGO')s.innerHTML=l})", LOGO)
    pg.evaluate("document.fonts.ready")
    pg.screenshot(path=out, type='png')
    b.close()
