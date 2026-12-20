import sys, asyncio
from playwright.async_api import async_playwright

html, outdir, n = sys.argv[1], sys.argv[2], int(sys.argv[3])

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.goto("file://" + html)
        await pg.wait_for_timeout(500)
        for i in range(1, n + 1):
            el = await pg.query_selector(f"#s{i}")
            await el.screenshot(path=f"{outdir}/{i:02d}.jpg", type="jpeg", quality=92)
        await b.close()

asyncio.run(main())
