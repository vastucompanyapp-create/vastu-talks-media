import sys, pathlib, subprocess, os
from playwright.sync_api import sync_playwright
LOGO = pathlib.Path(__file__).with_name('logo.svg.txt').read_text()
html, out, w, h, dur = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
stills = sys.argv[6:]  # if given: only render these times to PNG
fps = 30
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    pg = b.new_page(viewport={'width': w, 'height': h})
    pg.goto('file://' + str(pathlib.Path(html).resolve()))
    pg.evaluate("l=>document.querySelectorAll('span').forEach(s=>{if(s.textContent==='LOGO')s.innerHTML=l})", LOGO)
    pg.evaluate("document.fonts.ready")
    if stills:
        for s in stills:
            pg.evaluate(f"render({float(s)})")
            pg.screenshot(path=f"{out}_{s}.png")
    else:
        tmp = out + '.tmp.mp4'
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps), '-c:v', 'mjpeg', '-i', '-',
                               '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest',
                               '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', tmp], stdin=subprocess.PIPE)
        n = int(dur * fps)
        for i in range(n):
            pg.evaluate(f"render({i/fps})")
            ff.stdin.write(pg.screenshot(type='jpeg', quality=92))
        ff.stdin.close()
        if ff.wait() == 0:
            os.replace(tmp, out)
    b.close()
