"""Geçici DEMO görselleri üretir (illüstrasyon; işletmenin gerçek fotoğrafı DEĞİLDİR).
Gerçek fotoğraf için tools/optimize_images.py kullanın; aynı dosya adlarının üzerine yazılır."""
import numpy as np, os, random, math
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "img"); os.makedirs(OUT, exist_ok=True)
S = 2  # süper-örnekleme
PAL = dict(blush=(236,190,190), rose=(222,160,165), cream=(250,240,226), champ=(232,212,170), gold=(205,168,104),
           white=(255,252,247), sage=(168,184,150), sky=(190,212,230), mint=(196,224,210), peach=(244,196,160),
           lilac=(205,190,220), sun=(244,208,120), coral=(236,150,140), brown=(110,80,62))

def grad(w,h,top,bot):
    y=np.linspace(0,1,h)[:,None,None]; t=np.array(top)[None,None,:]; b=np.array(bot)[None,None,:]
    return Image.fromarray((t+(b-t)*y*np.ones((h,w,1))).astype("uint8")).convert("RGBA")

def balloon(d,x,y,r,c,rnd,string=True):
    if string:
        d.line([(x,y+r*1.05),(x+rnd.randint(-r//3,r//3),y+r*2.6)],fill=(200,190,180,150),width=max(1,r//18))
    d.ellipse((x-r,y-r,x+r,y+r*1.08),fill=c+(235,))
    d.polygon([(x-r*.12,y+r*1.08),(x+r*.12,y+r*1.08),(x,y+r*1.22)],fill=c+(235,))
    hl=tuple(min(255,v+45) for v in c)
    d.ellipse((x-r*.55,y-r*.7,x-r*.15,y-r*.3),fill=hl+(170,))

def flower(d,x,y,r,c,rnd):
    for k in range(7):
        a=k*2*math.pi/7+rnd.random()*.3; px,py=x+math.cos(a)*r*.62,y+math.sin(a)*r*.62
        d.ellipse((px-r*.55,py-r*.55,px+r*.55,py+r*.55),fill=c+(235,))
    d.ellipse((x-r*.35,y-r*.35,x+r*.35,y+r*.35),fill=PAL["sun"]+(240,))

def leaf(d,x,y,r,rnd):
    a=rnd.random()*6.28; c=(rnd.randint(130,160),rnd.randint(158,182),rnd.randint(122,146))
    d.ellipse((x-r,y-r*.4,x+r,y+r*.4),fill=c+(220,))

def arch_frame(d,cx,top,w,h,col,fill=None,width=10):
    d.rounded_rectangle((cx-w//2,top,cx+w//2,top+h),radius=w//2,outline=col+(255,),width=width,fill=fill)

def floral_arch(im,cx,top,w,h,cols,rnd,density=1.0):
    d=ImageDraw.Draw(im,"RGBA"); arch_frame(d,cx,top,w,h,PAL["gold"],fill=PAL["white"]+(70,),width=max(4,w//90))
    steps=int(160*density)
    for i in range(steps):
        t=i/steps; # yay boyunca ve yanlarda
        if t<.5: a=math.pi+t*2*math.pi/2*1; ang=math.pi+(t/.5)*math.pi
        else: ang=None
        ang=math.pi+ (i/steps)*math.pi
        x=cx+math.cos(ang)*w/2; y=top+w/2+math.sin(ang)*w/2
        for _ in range(2):
            jx,jy=rnd.gauss(0,w*.035),rnd.gauss(0,w*.035)
            r=rnd.randint(int(w*.03),int(w*.07))
            if rnd.random()<.3: leaf(d,x+jx,y+jy,r*1.2,rnd)
            else: flower(d,x+jx,y+jy,r,rnd.choice(cols),rnd)
    for side in (-1,1):  # sütun çiçekleri
        for i in range(34):
            y=top+w/2+rnd.random()*(h-w/2); x=cx+side*w/2+rnd.gauss(0,w*.03)
            r=rnd.randint(int(w*.03),int(w*.06))
            (leaf if rnd.random()<.3 else (lambda *a: None))(d,x,y,r*1.2,rnd) if False else None
            flower(d,x,y,r,rnd.choice(cols),rnd) if rnd.random()>.3 else leaf(d,x,y,r*1.2,rnd)

def garland(im,pts,cols,rnd,rmin,rmax,n=40):
    d=ImageDraw.Draw(im,"RGBA")
    for i in range(n):
        t=i/(n-1); x,y=pts(t); r=rnd.randint(rmin,rmax)
        balloon(d,x+rnd.gauss(0,r*.3),y+rnd.gauss(0,r*.3),r,rnd.choice(cols),rnd,string=False)

def table(im,cx,y,w,h,cloth,rnd,cake=True,candles=0):
    d=ImageDraw.Draw(im,"RGBA")
    d.rounded_rectangle((cx-w//2,y,cx+w//2,y+h*.14),radius=int(h*.04),fill=PAL["champ"]+(255,))
    d.polygon([(cx-w//2+4,y+h*.1),(cx+w//2-4,y+h*.1),(cx+w//2+w*.04,y+h),(cx-w//2-w*.04,y+h)],fill=cloth+(255,))
    for k in range(9): d.line([(cx-w//2+k*w/8,y+h*.14),(cx-w//2-w*.04+k*(w*1.08)/8,y+h)],fill=(0,0,0,18),width=3)
    if cake:
        bx,by=cx,y; 
        for i,(cw,ch,cc) in enumerate([(w*.26,h*.2,PAL["white"]),(w*.19,h*.18,PAL["blush"]),(w*.12,h*.16,PAL["white"])]):
            by-=ch; d.rounded_rectangle((bx-cw/2,by,bx+cw/2,by+ch),radius=int(ch*.2),fill=cc+(255,),outline=(0,0,0,25),width=2)
            d.line([(bx-cw/2+6,by+ch*.35),(bx+cw/2-6,by+ch*.35)],fill=PAL["gold"]+(200,),width=3)
        d.ellipse((bx-w*.012,by-h*.1,bx+w*.012,by-h*.02),fill=PAL["sun"]+(255,))
    for k in range(candles):
        px=cx-w*.4+k*(w*.8/max(1,candles-1)); ph=rnd.randint(int(h*.25),int(h*.5))
        d.rounded_rectangle((px-w*.012,y-ph,px+w*.012,y),radius=3,fill=PAL["cream"]+(255,))
        d.ellipse((px-w*.012,y-ph-h*.1,px+w*.012,y-ph),fill=PAL["sun"]+(255,))

def fairy(im,y0,sag,cols,rnd,n=18,r=6):
    d=ImageDraw.Draw(im,"RGBA"); w,_=im.size; pts=[]
    for i in range(n):
        t=i/(n-1); x=t*w; y=y0+math.sin(t*math.pi)*sag; pts.append((x,y))
    d.line(pts,fill=(120,92,70,140),width=3)
    glow=Image.new("RGBA",im.size,(0,0,0,0)); g=ImageDraw.Draw(glow)
    for x,y in pts[1:-1]:
        g.ellipse((x-r*4,y+r-r*4,x+r*4,y+r+r*4),fill=PAL["sun"]+(110,)); g.ellipse((x-r,y,x+r,y+r*2),fill=(255,244,200,255))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(r*1.2)))
    im.alpha_composite(glow)

def bokeh(im,rnd,cols,n=22):
    w,h=im.size; l=Image.new("RGBA",im.size,(0,0,0,0)); d=ImageDraw.Draw(l)
    for _ in range(n):
        r=rnd.randint(int(min(w,h)*.02),int(min(w,h)*.07)); x,y=rnd.randint(0,w),rnd.randint(0,h)
        d.ellipse((x-r,y-r,x+r,y+r),fill=rnd.choice(cols)+(rnd.randint(35,80),))
    im.alpha_composite(l.filter(ImageFilter.GaussianBlur(min(w,h)*.006)))

def finish(im,w,h):
    a=np.asarray(im.convert("RGB")).astype("float")
    yy,xx=np.mgrid[0:h*S,0:w*S]; v=1-.22*(((xx/(w*S)-.5)**2+(yy/(h*S)-.5)**2)*2)
    a*=v[...,None]; img=Image.fromarray(np.clip(a,0,255).astype("uint8"))
    return img.resize((w,h),Image.LANCZOS)

def scene(slug,w,h,fn,top,bot):
    rnd=random.Random(hash(slug)%1000+7); W,H=w*S,h*S
    im=grad(W,H,top,bot)
    # zemin
    d=ImageDraw.Draw(im,"RGBA"); d.rectangle((0,int(H*.8),W,H),fill=(255,248,238,110))
    fn(im,W,H,rnd)
    bokeh(im,rnd,[PAL["white"],PAL["champ"],PAL["blush"]],18)
    out=finish(im,w,h); out.save(os.path.join(OUT,slug+".webp"),"WEBP",quality=82,method=6)
    print(slug,os.path.getsize(os.path.join(OUT,slug+".webp"))//1024,"KB")

def s_dogum(im,W,H,r):
    c=[PAL["blush"],PAL["rose"],PAL["white"],PAL["champ"],PAL["peach"]]
    garland(im,lambda t:(W*(.05+.9*t),H*(.28-.2*math.sin(t*math.pi))),c,r,int(W*.05),int(W*.09),46)
    for x in (.16,.84): 
        d=ImageDraw.Draw(im,"RGBA"); [balloon(d,W*x+r.gauss(0,W*.03),H*(.5+k*.08),int(W*.07),r.choice(c),r) for k in range(3)]
    table(im,W//2,int(H*.66),int(W*.62),int(H*.26),PAL["white"],r,cake=True,candles=3)
def s_nisan(im,W,H,r):
    floral_arch(im,W//2,int(H*.12),int(W*.62),int(H*.7),[PAL["blush"],PAL["white"],PAL["rose"],PAL["champ"]],r)
    table(im,W//2,int(H*.76),int(W*.5),int(H*.16),PAL["cream"],r,cake=False,candles=5)
def s_soz(im,W,H,r):
    floral_arch(im,W//2,int(H*.14),int(W*.66),int(H*.66),[PAL["lilac"],PAL["blush"],PAL["white"],PAL["rose"]],r,1.2)
    table(im,W//2,int(H*.77),int(W*.55),int(H*.15),PAL["white"],r,cake=False,candles=3)
def s_baby(im,W,H,r):
    c=[PAL["sky"],PAL["white"],PAL["mint"],PAL["champ"],PAL["blush"]]
    d=ImageDraw.Draw(im,"RGBA")
    for _ in range(4): 
        cx,cy=r.randint(int(W*.15),int(W*.85)),r.randint(int(H*.1),int(H*.4)); 
        for k in range(5): d.ellipse((cx+k*W*.04-W*.07,cy-W*.035,cx+k*W*.04+W*.07,cy+W*.035),fill=(255,255,255,120))
    garland(im,lambda t:(W*(.12+.76*t),H*(.34-.12*math.sin(t*math.pi))),c,r,int(W*.06),int(W*.1),34)
    for x in (.2,.5,.8): balloon(d,W*x,H*(.5+r.random()*.06),int(W*.08),r.choice(c),r)
    table(im,W//2,int(H*.74),int(W*.5),int(H*.2),PAL["white"],r,cake=True)
def s_cocuk(im,W,H,r):
    c=[PAL["coral"],PAL["sun"],PAL["mint"],PAL["sky"],PAL["lilac"],PAL["peach"]]
    d=ImageDraw.Draw(im,"RGBA")
    pts=[(W*t/12,H*(.1+.06*math.sin(t))) for t in range(13)]
    d.line(pts,fill=(120,92,70,150),width=4)
    for i in range(12):
        x,y=pts[i]; d.polygon([(x,y),(pts[i+1][0],pts[i+1][1]),((x+pts[i+1][0])/2,y+H*.09)],fill=r.choice(c)+(240,))
    for _ in range(16): balloon(d,r.randint(0,W),r.randint(int(H*.25),int(H*.55)),int(W*r.uniform(.045,.075)),r.choice(c),r)
    table(im,W//2,int(H*.72),int(W*.6),int(H*.22),PAL["white"],r,cake=True)
def s_ozel(im,W,H,r):
    fairy(im,int(H*.1),int(H*.08),None,r,n=16,r=int(W*.008)); fairy(im,int(H*.2),int(H*.07),None,r,n=14,r=int(W*.007))
    d=ImageDraw.Draw(im,"RGBA")
    for x in (.15,.85):
        d.line([(W*x,H*.12),(W*x,H*.32)],fill=(120,92,70,150),width=3)
        d.rounded_rectangle((W*x-W*.045,H*.32,W*x+W*.045,H*.44),radius=14,fill=PAL["gold"]+(230,)); d.ellipse((W*x-W*.025,H*.35,W*x+W*.025,H*.41),fill=(255,244,200,255))
    table(im,W//2,int(H*.6),int(W*.78),int(H*.3),PAL["brown"],r,cake=False,candles=7)
    floral_arch(im,W//2,int(H*.16),int(W*.3),int(H*.4),[PAL["champ"],PAL["white"],PAL["peach"]],r,.6)
def s_teklif(im,W,H,r):
    fairy(im,int(H*.08),int(H*.05),None,r,n=18,r=int(W*.007))
    floral_arch(im,W//2,int(H*.14),int(W*.58),int(H*.66),[PAL["rose"],PAL["white"],PAL["blush"],PAL["coral"]],r,1.1)
    d=ImageDraw.Draw(im,"RGBA")
    for k in range(40): # kalp şeklinde mum/çiçek
        t=k/40*2*math.pi; x=16*math.sin(t)**3; y=-(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))
        flower(d,W/2+x*W*.014,H*.78+y*W*.014,int(W*.014),r.choice([PAL["rose"],PAL["coral"]]),r)
def s_hero(im,W,H,r):
    c=[PAL["blush"],PAL["white"],PAL["champ"],PAL["rose"],PAL["peach"]]
    floral_arch(im,int(W*.5),int(H*.1),int(W*.34),int(H*.72),[PAL["blush"],PAL["white"],PAL["rose"],PAL["champ"]],r,1.4)
    garland(im,lambda t:(W*(.05+.9*t),H*(.12+.28*(1-math.sin(t*math.pi))**2)),c,r,int(H*.06),int(H*.1),70)
    fairy(im,int(H*.04),int(H*.04),None,r,n=24,r=int(W*.004))
    table(im,int(W*.5),int(H*.78),int(W*.7),int(H*.14),PAL["white"],r,cake=False,candles=9)
def s_hakk(im,W,H,r):
    d=ImageDraw.Draw(im,"RGBA")
    d.polygon([(W*.38,H*.9),(W*.62,H*.9),(W*.58,H*.58),(W*.42,H*.58)],fill=PAL["champ"]+(255,))
    for _ in range(70):
        x,y=W*.5+r.gauss(0,W*.16),H*.42+r.gauss(0,H*.1)
        (leaf(d,x,y,W*.05,r) if r.random()<.35 else flower(d,x,y,int(W*r.uniform(.04,.075)),r.choice([PAL["blush"],PAL["white"],PAL["rose"],PAL["peach"]]),r))

T=(246,232,222); B=(228,198,176)
scene("hero",2000,1200,s_hero,(244,230,222),(226,196,176))
scene("dogum-gunu",1200,1500,s_dogum,(250,232,230),(236,196,190))
scene("nisan",1200,900,s_nisan,(244,236,226),(220,196,160))
scene("soz",1200,1500,s_soz,(240,232,238),(216,190,200))
scene("baby-shower",1200,1200,s_baby,(232,240,246),(204,220,230))
scene("cocuk-parti",1200,900,s_cocuk,(252,240,220),(240,206,176))
scene("ozel-davet",1200,1500,s_ozel,(62,44,38),(150,112,84))
scene("teklif",1200,1500,s_teklif,(70,48,50),(180,120,120))
scene("hakkimizda",1200,1500,s_hakk,(246,236,226),(226,200,176))
for f in os.listdir(OUT):
    if f.endswith("-800.webp"): os.remove(os.path.join(OUT,f))
