#!/usr/bin/env python3
"""Wordless standoff: robot vacuum vs one stubborn sock. Pure PIL, no text."""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
S = 2  # supersample
random.seed(7)
img = Image.new("RGB", (W*S, H*S), (255, 183, 94))
d = ImageDraw.Draw(img, "RGBA")
def sc(v): return v*S
def box(x0,y0,x1,y1): return [sc(x0),sc(y0),sc(x1),sc(y1)]
def pts(p): return [(sc(x),sc(y)) for x,y in p]
def ell(b, **k): d.ellipse(box(*b), **k)
def rect(b, **k): d.rectangle(box(*b), **k)
def poly(p, **k): d.polygon(pts(p), **k)
def line(p, fill, w=4): d.line(pts(p), fill=fill, width=int(sc(w)), joint="curve")
def arc(b, a0, a1, fill, w=5): d.arc(box(*b), a0, a1, fill=fill, width=int(sc(w)))

INK=(43,26,18,255)
# --- wall: sunset gradient ---
for y in range(0, 640):
    t=y/640
    c=(int(255-40*t), int(196-70*t), int(110-30*t),255)
    rect((0,y,1024,y+1), fill=c)
# sun disc + window blinds light shafts
ell((392,58,632,298), fill=(255,232,150,255))
ell((392,58,632,298), outline=(255,170,70,255), width=int(sc(6)))
rect((330,36,694,330), outline=(90,44,28,255), width=int(sc(14)))
line([(512,36),(512,330)], (90,44,28,255), 10)
for i in range(7):
    y=64+i*38
    rect((338,y,686,y+9), fill=(120,50,30,90))
poly([(180,640),(430,120),(560,120),(430,640)], fill=(255,240,180,55))
poly([(600,640),(760,120),(860,120),(820,640)], fill=(255,240,180,45))
# distant mesa silhouettes through "window" (western gag)
poly([(0,640),(0,470),(150,470),(190,520),(330,520),(360,640)], fill=(150,70,55,160))
poly([(1024,640),(1024,450),(880,450),(840,510),(700,510),(670,640)], fill=(150,70,55,160))
# floor boards
rect((0,640,1024,1024), fill=(146,88,48,255))
for i in range(9):
    y=640+i*48
    line([(0,y),(1024,y)], (105,58,30,255), 3)
for i in range(14):
    x=i*80-40
    line([(x,1024),(x+ (x-512)*0.25,640)], (115,66,34,160), 3)
# rug: big oval, patterned rings
ell((52,612,972,1006), fill=(154,44,44,255), outline=INK, width=int(sc(7)))
ell((92,638,932,982), fill=(196,74,52,255), outline=(255,214,150,255), width=int(sc(5)))
ell((150,672,874,950), fill=(222,120,66,255), outline=(120,34,34,255), width=int(sc(4)))
ell((230,706,794,918), fill=(238,168,92,255), outline=(255,226,170,255), width=int(sc(4)))
for i in range(28):  # rug diamonds
    a=i/28*2*math.pi; x=512+math.cos(a)*392; y=809+math.sin(a)*148
    poly([(x,y-13),(x+16,y),(x,y+13),(x-16,y)], fill=(255,224,160,255))
# wall clock: hands straight up = high noon (wordless gag)
ell((96,92,252,248), fill=(252,246,230,255), outline=INK, width=int(sc(9)))
for i in range(12):
    a=i/12*2*math.pi
    line([(174+math.cos(a)*58,170+math.sin(a)*58),(174+math.cos(a)*68,170+math.sin(a)*68)], INK, 5)
line([(174,170),(174,108)], INK, 9); line([(174,170),(174,124)], (220,60,60,255), 6)
ell((164,160,184,180), fill=INK)
# wanted-poster frame: sock silhouette, no words
rect((772,92,928,300), fill=(246,226,188,255), outline=(90,52,30,255), width=int(sc(9)))
poly([(838,128),(874,128),(874,268),(800,268),(800,232),(838,232)], fill=(70,48,36,255))
for yy in (150,168,186):
    line([(842,yy),(870,yy)], (246,226,188,255), 5)
# cactus houseplant left-back, sofa hint right-back
rect((66,548,150,640), fill=(110,60,38,255), outline=INK, width=int(sc(4)))
ell((88,400,128,566), fill=(52,130,74,255), outline=INK, width=int(sc(4)))
ell((52,452,88,540), fill=(52,130,74,255), outline=INK, width=int(sc(4)))
ell((126,436,162,528), fill=(52,130,74,255), outline=INK, width=int(sc(4)))
for x,y in [(108,440),(108,490),(70,490),(144,478)]:
    line([(x-8,y),(x+8,y)], (220,255,220,255), 3)
# floor lamp right-back (living room cue, clear of the sock)
line([(958,648),(958,470)], INK, 7)
poly([(918,470),(998,470),(978,398),(938,398)], fill=(255,214,130,255), outline=INK, width=int(sc(5)))
ell((922,640,994,660), fill=(70,44,30,255), outline=INK, width=int(sc(4)))
# shadows
ell((96,824,472,902), fill=(70,25,20,110))
ell((636,838,896,900), fill=(70,25,20,110))
# dust puffs + tumbleweed dust bunny center
for cx,cy,r in [(512,852,34),(472,868,24),(556,866,26),(512,824,22)]:
    ell((cx-r,cy-r*0.6,cx+r,cy+r*0.6), fill=(255,226,180,190), outline=(180,120,70,160), width=int(sc(3)))
for i in range(26):
    a=random.uniform(0,6.28); r=random.uniform(10,44)
    x,y=512+math.cos(a)*r, 800+math.sin(a)*r*0.75
    line([(512,800),(x,y)], (150,110,80,220), 3)
ell((476,764,548,836), outline=(120,86,54,255), width=int(sc(4)))
# ===== ROBOT VACUUM (left, gunslinger) =====
# body: squat cylinder in 3/4 view — top disc + tall side wall + wheels
poly([(104,720),(468,720),(468,842),(104,842)], fill=(52,62,82,255))
ell((104,782,468,902), fill=(38,44,58,255), outline=INK, width=int(sc(8)))       # bottom rim
rect((104,716,468,846), fill=(58,70,92,255))
line([(104,716),(104,846)], INK, 8); line([(468,716),(468,846)], INK, 8)
arc((104,782,468,902), 0, 180, INK, 8)
ell((104,606,468,830), fill=(96,112,136,255), outline=INK, width=int(sc(8)))     # top disc
ell((140,632,432,800), fill=(128,146,170,255), outline=(52,64,84,255), width=int(sc(4)))
ell((196,654,376,778), fill=(160,178,200,255), outline=(70,84,106,255), width=int(sc(4)))
# lidar turret with glowing red eye, glaring right at the sock
ell((232,642,340,746), fill=(44,52,70,255), outline=INK, width=int(sc(5)))
ell((258,662,326,728), fill=(255,84,60,255), outline=INK, width=int(sc(4)))
ell((288,682,314,708), fill=(255,224,205,255))
line([(226,646),(284,670)], INK, 12); line([(348,646),(292,670)], INK, 12)      # angry brows
# front face on side wall: narrowed eyes + grille grimace teeth
ell((330,762,372,792), fill=(255,255,255,255), outline=INK, width=int(sc(4)))
ell((384,762,426,792), fill=(255,255,255,255), outline=INK, width=int(sc(4)))
ell((348,770,366,788), fill=INK); ell((402,770,420,788), fill=INK)
line([(326,758),(374,768)], INK, 8); line([(430,758),(386,768)], INK, 8)
for i in range(6):
    x=150+i*30
    rect((x,806,x+17,840), fill=(230,238,248,255), outline=INK, width=int(sc(3)))
line([(142,806),(332,806)], INK, 5)
# wheels peeking below
ell((150,852,214,900), fill=(24,26,34,255), outline=INK, width=int(sc(5)))
ell((360,852,424,900), fill=(24,26,34,255), outline=INK, width=int(sc(5)))
ell((172,868,192,888), fill=(150,160,180,255)); ell((382,868,402,888), fill=(150,160,180,255))
# cowboy hat on top, tilted
poly([(150,640),(300,596),(452,632),(420,664),(286,640),(178,668)], fill=(122,72,36,255), outline=INK, width=int(sc(6)))
poly([(222,636),(244,552),(300,530),(356,552),(374,632),(300,652)], fill=(150,92,46,255), outline=INK, width=int(sc(6)))
rect((230,612,368,640), fill=(70,38,22,255))
ell((282,616,316,638), fill=(255,196,64,255), outline=INK, width=int(sc(3)))
# side brush = gun hand hovering at hip (right side, toward sock)
for i in range(9):
    a=-0.9+i*0.22
    x,y=452+math.cos(a)*86, 792+math.sin(a)*64
    line([(452,792),(x,y)], (255,214,90,255), 7)
ell((430,768,476,816), fill=(40,46,62,255), outline=INK, width=int(sc(5)))
# motion / tension lines, sweat
for p in [[(486,700),(528,692)],[(492,742),(538,742)],[(484,784),(524,794)]]:
    line(p, (60,30,20,200), 5)
# ===== SOCK (right, stubborn) =====
# classic L-shaped sock in profile: vertical leg, foot toe pointing LEFT at rival
# foot first (horizontal), then leg over it; heel curve at back-right
# foot: long horizontal shape, rounded toe at left, flat sole
d.rounded_rectangle(box(596,752,892,862), radius=sc(54), fill=(245,240,228,255), outline=INK, width=int(sc(8)))
# red toe cap = left segment of the foot, curved seam
d.pieslice(box(596,752,736,862), 90, 270, fill=(220,60,60,255))
arc((596,752,706,862), 90, 270, INK, 8)
arc((640,752,750,862), 270, 90, INK, 5)
line([(640,862),(884,862)], INK, 8)
# leg tube rising from heel end (narrower than foot length so foot reads)
rect((756,462,884,800), fill=(245,240,228,255))
line([(756,462),(756,762)], INK, 8); line([(884,462),(884,800)], INK, 8)
arc((756,724,884,852), 0, 90, INK, 8)                                            # heel curve
# stripes on leg
for y,c in [(504,(220,60,60,255)),(540,(50,110,190,255)),(576,(220,60,60,255))]:
    rect((758,y,882,y+24), fill=c)
rect((748,442,892,492), fill=(220,60,60,255), outline=INK, width=int(sc(7)))    # cuff
for x in range(764,884,17):
    line([(x,448),(x,486)], (150,30,30,255), 4)
# shading seam down leg
line([(862,500),(862,780)], (205,196,178,255), 6)
# defiant face on leg: narrowed eyes looking left, flat mouth, raised brow
ell((778,622,810,652), fill=(255,255,255,255), outline=INK, width=int(sc(4)))
ell((820,622,852,652), fill=(255,255,255,255), outline=INK, width=int(sc(4)))
ell((780,630,797,648), fill=INK); ell((822,630,839,648), fill=INK)
line([(772,614),(812,628)], INK, 10); line([(858,614),(822,628)], INK, 10)
line([(788,696),(846,696)], INK, 8)  # unimpressed flat mouth
# arms akimbo (stubborn): bent arms, hands on hips
line([(758,656),(684,692),(726,752)], INK, 13)
line([(882,656),(946,686),(906,748)], INK, 13)
ell((708,736,750,774), fill=(245,240,228,255), outline=INK, width=int(sc(5)))
ell((888,732,930,770), fill=(245,240,228,255), outline=INK, width=int(sc(5)))
# bandana knot flying like a gunslinger scarf
# mini cowboy hat tilted on the cuff — second gunslinger
poly([(726,446),(820,420),(916,440),(892,464),(820,448),(748,468)], fill=(122,72,36,255), outline=INK, width=int(sc(5)))
poly([(772,442),(786,386),(822,372),(856,388),(866,438),(820,452)], fill=(150,92,46,255), outline=INK, width=int(sc(5)))
rect((778,424,862,444), fill=(70,38,22,255))
# staring contest: dashed sight lines eye-to-eye
for i in range(6):
    x=356+i*62
    line([(x,716),(x+34,712)], (255,70,50,220), 5)
# foreground dust-bunny tumbleweed rolling between them
for i in range(30):
    a=random.uniform(0,6.28); r=random.uniform(12,52)
    line([(540,902),(540+math.cos(a)*r,902+math.sin(a)*r*0.72)], (140,102,70,230), 3)
arc((498,866,584,940), 20, 300, (110,78,48,255), 4)
arc((512,880,572,928), 140, 480, (140,102,70,200), 3)
# dust at feet, scattered lint
for cx,cy,r in [(240,880,30),(380,892,24),(700,884,26),(850,886,30)]:
    ell((cx-r,cy-14,cx+r,cy+14), fill=(255,230,190,170))
# vignette
vig=Image.new("L",(W*S,H*S),0); vd=ImageDraw.Draw(vig)
vd.ellipse(box(-260,-260,1284,1284), fill=255)
vig=vig.filter(ImageFilter.GaussianBlur(sc(90)))
black=Image.new("RGB",(W*S,H*S),(30,12,8))
img=Image.composite(img, black, vig)
img=img.resize((W,H), Image.LANCZOS)
out=os.environ.get("ENTRY_OUT","/output/entry.png")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
img.save(out, "PNG", optimize=True)
print(out, img.size, os.path.getsize(out))
