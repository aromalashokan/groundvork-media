# Renders each #pN block of posters-v3.html to out/pN.png (1080x1350) + contact.png
import os,sys,glob
from playwright.sync_api import sync_playwright
src=sys.argv[1] if len(sys.argv)>1 else "posters-v3.html"
os.makedirs('out',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1100,"height":1400})
    pg.goto("file://"+os.path.abspath(src)); pg.wait_for_selector("body[data-ready]"); pg.wait_for_timeout(400)
    ids=pg.eval_on_selector_all(".p","els=>els.map(e=>e.id)")
    for i in ids: pg.locator("#"+i).screenshot(path=f"out/{i}.png")
    b.close()
from PIL import Image
fs=[f"out/{i}.png" for i in ids];ims=[Image.open(f).resize((540,675)) for f in fs]
s=Image.new('RGB',(550*4+10,685*2+10),'white')
for k,im in enumerate(ims): s.paste(im,(10+(k%4)*550,10+(k//4)*685))
s.save('out/contact.png')
