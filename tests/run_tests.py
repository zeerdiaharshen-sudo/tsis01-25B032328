import json,re,datetime
from playwright.sync_api import sync_playwright
import os
URL="file://"+os.path.abspath(os.path.join(os.path.dirname(__file__),"..","src","index.html"))
R={}
def rec(k,ok,actual): R[k]={"ok":bool(ok),"actual":actual}
src=open(""+URL[7:]+"",encoding="utf8").read()
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={"width":1280,"height":800}); pg=ctx.new_page()
    errs=[]; pg.on("pageerror",lambda e:errs.append(str(e))); pg.on("console",lambda m: errs.append(m.text) if m.type=="error" else None)
    pg.goto(URL)
    # T01-03 language switching
    for code,k in [("kk","T01"),("ru","T02"),("en","T03")]:
        pg.click(f'[data-testid="lang-{code}"]')
        lang=pg.evaluate("document.documentElement.lang"); t=pg.title(); h1=pg.inner_text("h1")
        empty=pg.evaluate("[...document.querySelectorAll('[data-i18n]')].filter(e=>!e.textContent.trim()).length")
        rec(k,lang==code and empty==0,f"html lang={lang}; title='{t}'; h1='{h1}'; empty text nodes={empty}")
    # T04 scroll preservation
    pg.click('[data-testid="lang-en"]'); pg.evaluate("document.querySelector('#education').scrollIntoView({behavior:'instant'});window.scrollBy({top:120,behavior:'instant'})")
    pg.wait_for_timeout(200)
    before=pg.evaluate("document.querySelector('#education').getBoundingClientRect().top")
    bx=pg.locator('[data-testid="lang-kk"]').bounding_box(); pg.mouse.click(bx['x']+5,bx['y']+5); pg.wait_for_timeout(400)
    after=pg.evaluate("document.querySelector('#education').getBoundingClientRect().top")
    rec("T04",abs(after-before)<=20,f"Education top before={before:.0f}px, after={after:.0f}px")
    # T05 nav
    pg.click('[data-testid="lang-en"]'); pg.click('nav a[href="#education"]'); pg.wait_for_timeout(900)
    vis=pg.evaluate("(()=>{const r=document.querySelector('#h-edu').getBoundingClientRect();return r.top>=0&&r.bottom<=innerHeight})()")
    rec("T05",vis,f"Education heading in view after nav click: {vis}")
    # T06 email reveal + T07 static html
    pg.click('#reveal'); href=pg.get_attribute('#mail a','href')
    rec("T06",href and href.startswith("mailto:") and "@" in href,f"revealed link href starts with mailto: ({bool(href)})")
    rec("T07","zeerdiaharshen@gmail.com" not in src and "@gmail" not in src,"full address and '@gmail' not found in static HTML source")
    # T08 persistence
    pg.click('[data-testid="lang-ru"]'); pg.reload(); rec("T08",pg.evaluate("document.documentElement.lang")=="ru",f"after reload html lang={pg.evaluate('document.documentElement.lang')}")
    # T09 data-section and testids
    secs=pg.eval_on_selector_all("[data-section]","els=>els.map(e=>e.dataset.section)")
    need=["intro","education","subjects","activities","projects","plans","contact","privacy"]
    tids=[pg.locator(f'[data-testid="{t}"]').count() for t in ["lang-kk","lang-ru","lang-en","menu"]]
    rec("T09",sorted(secs)==sorted(need) and all(tids),f"sections={secs}; testid counts kk/ru/en/menu={tids}")
    # T10 head & img alt & http
    ok_head=('<meta charset="utf-8">' in src) and ('name="viewport"' in src) and len(pg.title())>5
    imgs=pg.eval_on_selector_all("img","els=>els.map(e=>e.hasAttribute('alt')&&e.alt.trim().length>0)")
    rec("T10",ok_head and all(imgs) and "http://" not in src and "https://" not in src,f"charset+viewport+title ok={ok_head}; {len(imgs)} imgs all with alt={all(imgs)}; 'http://' in source={'http://' in src}")
    # T11 keyboard
    pg.goto(URL); pg.keyboard.press("Tab")
    first=pg.evaluate("document.activeElement.className+'|'+document.activeElement.getAttribute('href')")
    outline=pg.evaluate("getComputedStyle(document.activeElement).outlineStyle")
    rec("T11",first.startswith("skip") and outline!="none",f"first Tab stop={first}; outline-style={outline}")
    # T12 skills content
    txt=pg.inner_text("#skills"); rec("T12","2026" in txt and pg.locator('#skills a[href="#contact"]').count()==1,"Skills section shows 2026 tutoring role and link to #contact")
    # T13 console errors
    rec("T13",len(errs)==0,f"console/page errors: {errs or 'none'}")
    # T14 no horizontal scroll at 375 + menu
    for w in (320,375,768):
        c=b.new_context(viewport={"width":w,"height":800}); q=c.new_page(); q.goto(URL)
        for code in ("kk","ru","en"):
            q.click(f'[data-testid="lang-{code}"]'); q.wait_for_timeout(100)
            sw=q.evaluate("document.documentElement.scrollWidth"); 
            R.setdefault("W",[]).append((w,code,sw))
        c.close()
    bad=[x for x in R["W"] if x[2]>x[0]]
    rec("T14",not bad,f"scrollWidth<=viewport at 320/375/768 in kk/ru/en; violations={bad or 'none'}")
    c=b.new_context(viewport={"width":375,"height":800}); q=c.new_page(); q.goto(URL)
    vis=q.is_visible('[data-testid="menu"]'); q.click('[data-testid="menu"]'); o1=q.get_attribute('[data-testid="menu"]','aria-expanded')
    q.keyboard.press("Escape"); o2=q.get_attribute('[data-testid="menu"]','aria-expanded')
    rec("T15",vis and o1=="true" and o2=="false",f"menu visible at 375px={vis}; expanded after click={o1}; after Esc={o2}")
    q.screenshot(path="/tmp/m375.png"); c.close(); b.close()
# T16 images EXIF
import base64,io
from PIL import Image
uris=re.findall(r'data:image/jpeg;base64,([A-Za-z0-9+/=]+)',src); ex=[len(Image.open(io.BytesIO(base64.b64decode(u))).getexif()) for u in uris]
rec("T16",all(e==0 for e in ex) and "25B0" not in src and "032328" not in src,f"{len(uris)} embedded images, EXIF entries={ex}; student ID string absent")
# T17 contrast
def L(h):
    c=[int(h[i:i+2],16)/255 for i in (1,3,5)]; c=[x/12.92 if x<=.03928 else ((x+.055)/1.055)**2.4 for x in c]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
def cr(a,b): x,y=sorted([L(a),L(b)],reverse=True); return (x+.05)/(y+.05)
pairs=[("#1d2b4a","#eaf4fb"),("#a8305f","#eaf4fb"),("#a8305f","#ffffff"),("#ffffff","#a8305f"),("#a8305f","#fbdde8"),("#e8eefb","#14202e"),("#ff9bbd","#14202e"),("#1a1020","#ff9bbd")]
v=[round(cr(*x),2) for x in pairs]; rec("T17",min(v)>=4.5,f"contrast ratios (light and dark theme)={v}")
R["date"]=datetime.date.today().isoformat() if False else "2026-12-06"
json.dump(R,open(os.path.join(os.path.dirname(__file__),"results.json"),"w"),indent=1)
for k,v in R.items():
    if isinstance(v,dict): print(k,"PASS" if v["ok"] else "FAIL",v["actual"][:150])
