"""逐格算繪 player/index.html（時間由外部給，畫面可重現）。

  預覽幾格： uv run --with playwright python -I scripts/render.py stills out/stills 0.5 3 6 8.5 11 14
  整支影片： uv run --with playwright python -I scripts/render.py video out/motion_manga.mp4 [fps]
"""
import subprocess, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
URL = (ROOT / 'player' / 'index.html').as_uri() + '?rec'
mode, out = sys.argv[1], Path(sys.argv[2])

with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', headless=True,
                          args=['--force-device-scale-factor=1', '--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    pg.goto(URL); pg.evaluate('window.__ready')
    if mode == 'stills':
        out.mkdir(parents=True, exist_ok=True)
        for t in sys.argv[3:]:
            pg.evaluate(f'__render({t})')
            pg.screenshot(path=str(out / f't{float(t):05.2f}.jpg'), quality=88, type='jpeg')
    else:
        fps = int(sys.argv[3]) if len(sys.argv) > 3 else 30
        dur = pg.evaluate('__DURATION')
        out.parent.mkdir(parents=True, exist_ok=True)
        ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps), '-i', '-',
                               '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-preset', 'slow', '-movflags', '+faststart', str(out)],
                              stdin=subprocess.PIPE)
        n = int(dur * fps)
        for i in range(n):
            pg.evaluate(f'__render({i / fps})')
            ff.stdin.write(pg.screenshot(type='png'))
            if i % 60 == 0: print(f'{i}/{n}', flush=True)
        ff.stdin.close(); ff.wait()
    b.close()
