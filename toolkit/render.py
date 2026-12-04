from playwright.sync_api import sync_playwright
names={1:"Day1 Sat - Meet Groundvork",2:"Day2 Sun - Myth vs Fact",3:"Day3 Mon - Brand Refresh",4:"Day4 Tue - Kerala MSMEs",5:"Day5 Wed - WhatsApp Leads",6:"Day6 Thu - Meta Ads Check",7:"Day7 Fri - Marketing Headache"}
import os; os.makedirs('out3',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1100,"height":1400})
    pg.goto("file://"+__import__("os").path.abspath("posters.html")+""); pg.wait_for_selector("body[data-ready]"); pg.wait_for_timeout(300)
    for i,n in names.items(): pg.locator(f"#p{i}").screenshot(path=f"out3/{n}.png")
    b.close()
from PIL import Image;import glob
fs=sorted(glob.glob('out3/*.png'));ims=[Image.open(f).resize((360,450)) for f in fs]
s=Image.new('RGB',(370*4+10,460*2+10),'white')
for k,im in enumerate(ims): s.paste(im,(10+(k%4)*370,10+(k//4)*460))
s.save('contact.png')
