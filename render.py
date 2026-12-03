import glob, os, asyncio
from playwright.async_api import async_playwright
from PIL import Image

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 1080, 'height': 1350})
        for f in sorted(glob.glob('posts/*/*.html')):
            out = f.replace('posts/', 'out/', 1).replace('.html', '.jpg')
            if os.path.exists(out):
                continue
            os.makedirs(os.path.dirname(out), exist_ok=True)
            await pg.goto('file://' + os.path.abspath(f))
            await pg.wait_for_load_state('networkidle')
            await pg.wait_for_timeout(600)
            await pg.screenshot(path='tmp.png')
            Image.open('tmp.png').convert('RGB').save(out, quality=92)
        await b.close()

asyncio.run(main())
