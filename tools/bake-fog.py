"""Bake the three mist layers into transparent WebP images (run only when the mist design changes).

Each layer = radial-gradient wisps + tiled fog-density.svg alpha mask + Gaussian blur, rendered once in
Chrome. The page then animates plain bitmaps; live blur/mask on the animated full-viewport layers made
the page very slow on integrated or software-composited GPUs.

Usage: python -m http.server 4173 --bind 127.0.0.1 (repo root), then
       python tools/bake-fog.py .      (needs: pip install playwright pillow; Chrome installed)
"""
import sys, io
from playwright.sync_api import sync_playwright
from PIL import Image
site = sys.argv[1] if len(sys.argv) > 1 else '.'
grads = {'far': 'radial-gradient(ellipse 12% 2.8% at 18% 38%, var(--paper) 0%, color-mix(in srgb, var(--paper) 85%, transparent) 32%, transparent 100%), radial-gradient(ellipse 20% 2% at 54% 48%, var(--paper) 0%, transparent 100%), radial-gradient(ellipse 9% 3% at 86% 34%, var(--paper) 0%, transparent 100%), radial-gradient(ellipse 14% 2.2% at 68% 80%, var(--light-fog) 0%, transparent 100%)', 'middle': 'radial-gradient(ellipse 10% 2.5% at 55% 50%, var(--paper) 0%, color-mix(in srgb, var(--paper) 85%, transparent) 25%, transparent 100%), radial-gradient(ellipse 16% 1.8% at 20% 70%, var(--paper) 0%, transparent 100%), radial-gradient(ellipse 9% 2.5% at 80% 58%, var(--light-fog) 0%, transparent 100%), radial-gradient(ellipse 12% 2% at 95% 84%, var(--paper) 0%, transparent 100%)', 'near': 'radial-gradient(ellipse 9% 2% at 74% 72%, var(--paper) 0%, color-mix(in srgb, var(--paper) 90%, transparent) 35%, transparent 100%), radial-gradient(ellipse 12% 1.6% at 35% 88%, var(--paper) 0%, transparent 100%), radial-gradient(ellipse 7% 2.6% at 45% 36%, var(--paper) 0%, transparent 100%), radial-gradient(ellipse 17% 1.8% at 10% 55%, var(--paper) 0%, transparent 100%)'}
mask_pos = {'far': '0 0', 'middle': '170px 90px', 'near': '370px 20px'}
blur = {'desktop': {'far':28,'middle':18,'near':12}, 'mobile': {'far':20,'middle':18,'near':12}}
refs = {'desktop': (1600, 1000, 2), 'mobile': (400, 860, 1)}  # reference viewport, downscale factor
# old .fog box: inset -30% => 160% x 160% of viewport. New box: inset -8% -30% => crop rows 22/160..138/160
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    for name, (vw, vh, down) in refs.items():
        W, H = int(vw*1.6), int(vh*1.6)
        pg = b.new_page(viewport={'width': W, 'height': H})
        for k in grads:
            html = f'''<style>html,body{{margin:0;background:transparent}}:root{{--paper:#eff1ee;--light-fog:#c1c5ca}}
            div{{position:absolute;inset:0;width:{W}px;height:{H}px;background:{grads[k]};filter:blur({blur[name][k]}px);
            mask-image:url("http://127.0.0.1:4173/assets/img/fog-density.svg");mask-size:640px 320px;mask-repeat:repeat;mask-mode:alpha;mask-position:{mask_pos[k]}}}</style><div></div>'''
            pg.goto('http://127.0.0.1:4173/404.html'); pg.set_content(html); pg.wait_for_timeout(800)
            im = Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert('RGBA')
            top, bot = round(H*22/160), round(H*138/160)
            im = im.crop((0, top, W, bot))
            im = im.resize((im.width//down, im.height//down), Image.LANCZOS)
            out = f'{site}/assets/img/fog-{k}{"-mobile" if name=="mobile" else ""}.webp'
            im.save(out, 'WEBP', quality=82, method=6)
            print(out, im.size, 'alpha max', im.getchannel('A').getextrema())
        pg.close()
    b.close()
