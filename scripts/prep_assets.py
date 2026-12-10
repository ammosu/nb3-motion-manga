"""NB3 原始圖層 → player/assets（WebP，縮到 1/1.3）。"""
from pathlib import Path
from PIL import Image
root = Path(__file__).resolve().parent.parent
out = root / 'player' / 'assets'; out.mkdir(parents=True, exist_ok=True)
L = root / 'layers' / 'decomp1'
S = (1920, 1280)  # 2496x1664 的 0.769 倍
jobs = {
    'bg': (L / 'mm_bg.jpg', S), 'lion': (L / 'mm_decomp_1.png', S), 'bus': (L / 'mm_decomp_2.png', S),
    'girl': (L / 'mm_decomp_3.png', S), 'palanquin': (L / 'mm_decomp_4.png', S),
}
for i in (1, 2, 3):
    jobs[f'panel{i}'] = (root / 'panels' / f'mm_panel{i}.jpg', (1360, 765))
for name, (src, size) in jobs.items():
    im = Image.open(src)
    im = im.convert('RGBA' if im.mode in ('RGBA', 'LA', 'P') else 'RGB').resize(size, Image.LANCZOS)
    im.save(out / f'{name}.webp', quality=88, method=6)
    print(name, im.size, im.mode, (out / f'{name}.webp').stat().st_size // 1024, 'KB')
