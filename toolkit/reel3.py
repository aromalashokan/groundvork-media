# Export a reel from reels-v3.html: python3 reel3.py a out.mp4  (silent H.264, 30fps)
import sys,os,subprocess
from playwright.sync_api import sync_playwright
r,out=sys.argv[1],sys.argv[2]; fps=30
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1080,"height":1920})
    pg.goto("file://"+os.path.abspath("reels-v3.html")+"?r="+r); pg.wait_for_selector("body[data-ready]")
    dur=pg.evaluate("DURATION"); n=int(dur*fps)
    ff=subprocess.Popen(["ffmpeg","-v","error","-y","-f","image2pipe","-framerate",str(fps),"-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","-movflags","+faststart","-an",out],stdin=subprocess.PIPE)
    for i in range(n):
        pg.evaluate(f"render({i/fps})")
        ff.stdin.write(pg.screenshot(type="png"))
    ff.stdin.close(); ff.wait(); b.close()
print(out,dur)
