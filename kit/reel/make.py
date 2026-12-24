"""使い方: python3 kit/reel/make.py 出力先 名前[:pr] ...   --still を付けると確認用の静止画だけ作る"""
import sys, asyncio, subprocess, os
from playwright.async_api import async_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scripts import R
args=[x for x in sys.argv[1:] if x!="--still"]; still="--still" in sys.argv
out=args[0]; names=args[1:] or list(R)
page_url="file://"+os.path.join(os.path.dirname(os.path.abspath(__file__)),"engine.html")
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
    for nm in names:
      key,_,pr=nm.partition(":"); pg=await b.new_page(viewport={"width":1080,"height":1920})
      await pg.goto(page_url); T=await pg.evaluate("([r,p])=>load(r,p)",[R[key],bool(pr)])
      await pg.wait_for_timeout(300); name=key+("_pr" if pr else "")
      if still:
        ts=[0]; t=0
        for s in R[key]: ts.append(t+s["dur"]-.05); t+=s["dur"]
        for i,x in enumerate(ts):
          await pg.evaluate("t=>seek(t)",x); await pg.screenshot(path=f"{out}/{name}_{i}.jpg",type="jpeg",quality=80)
          bad=await pg.evaluate("()=>[...document.querySelectorAll('.sc')].filter(s=>s.style.display=='block').flatMap(s=>[...s.querySelectorAll('.a')].filter(e=>e.scrollWidth>e.clientWidth+2).map(e=>e.textContent))")
          if bad: print("はみ出し",name,i,bad)
      else:
        ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-c:v","mjpeg","-r","30","-i","-","-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p","-movflags","+faststart",f"{out}/{name}.mp4"],stdin=subprocess.PIPE)
        for f in range(round(T*30)):
          await pg.evaluate("t=>seek(t)",f/30+1e-6); ff.stdin.write(await pg.screenshot(type="jpeg",quality=93))
        ff.stdin.close(); ff.wait()
      print(name,round(T,1)); await pg.close()
    await b.close()
asyncio.run(main())
