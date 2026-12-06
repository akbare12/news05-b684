from PIL import Image, ImageDraw, ImageFont
import math, random
W=H=1024
img=Image.new('RGB',(W,H),(238,232,216)); d=ImageDraw.Draw(img)
S='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SER='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
def F(p,s): return ImageFont.truetype(p,s)
def T(x,y,s,f,c=(20,20,20),a='la'): d.text((x,y),s,font=f,fill=c,anchor=a)
def wrap(s,f,w):
    out=[]; cur=''
    for wd in s.split():
        t=(cur+' '+wd).strip()
        if d.textlength(t,font=f)<=w: cur=t
        else: out.append(cur); cur=wd
    if cur: out.append(cur)
    return out
def block(x,y,s,f,w,c=(25,25,25),lh=None):
    lh=lh or f.size+3
    for ln in wrap(s,f,w): T(x,y,ln,f,c); y+=lh
    return y
def pill(x,y,s,col):
    f=F(B,10); w=d.textlength(s,font=f)+12
    d.rounded_rectangle([x,y,x+w,y+16],8,fill=col); T(x+w/2,y+2,s,f,(255,255,255),'ma'); return x+w
def pill_r(xr,y,s,col):
    f=F(B,10); w=d.textlength(s,font=f)+12; return pill(xr-w,y,s,col)
# masthead deep teal (distinct shade)
d.rectangle([0,0,W,116],fill=(10,44,52))
d.rectangle([0,116,W,122],fill=(198,40,40))
T(24,10,'THE WORLD IN ONE PAGE',F(B,15),(240,200,90))
T(24,32,'Saturday 5 December 2026',F(SER,44),(250,246,230))
T(1000,14,'24 STORIES',F(B,15),(250,246,230),'ra')
T(1000,36,'12 PICTURED',F(B,15),(240,200,90),'ra')
T(1000,84,'wire + aggregator pool',F(S,12),(190,215,218),'ra')
# ticker
d.rectangle([0,122,W,148],fill=(198,40,40))
T(16,127,'LIVE WIRE  •  Fujian tunnel fire kills 26  •  Gambia votes with marbles  •  123 drones over Ukraine  •  Bitcoin below $50k',F(B,13),(255,255,255))
def _scene_raw(x,y,w,h,kind,bg):
    d.rounded_rectangle([x,y,x+w,y+h],8,fill=bg)
    cx,cy=x+w//2,y+h//2
    if kind=='fire':
        for i,dx in enumerate(range(-38,44,16)):
            d.polygon([(cx+dx,cy+34),(cx+dx+9,cy-30-i%3*8),(cx+dx+18,cy+34)],fill=(240,120,30) if i%2 else (250,190,50))
        d.rectangle([x+8,y+h-16,x+w-8,y+h-8],fill=(40,30,30))
    elif kind=='ballot':
        d.rectangle([cx-44,cy-6,cx+44,cy+40],fill=(245,240,220)); d.rectangle([cx-44,cy-6,cx+44,cy+4],fill=(30,90,140))
        for dx,dy,c in [(-24,-34,(220,50,50)),(0,-44,(250,200,60)),(24,-34,(60,160,90))]: d.ellipse([cx+dx-11,cy+dy-11,cx+dx+11,cy+dy+11],fill=c)
    elif kind=='drone':
        for dx,dy in [(-42,-24),(0,-38),(42,-20),(-20,8),(26,14)]:
            d.line([cx+dx-14,cy+dy-8,cx+dx+14,cy+dy+8],fill=(30,30,40),width=3); d.line([cx+dx-14,cy+dy+8,cx+dx+14,cy+dy-8],fill=(30,30,40),width=3)
            d.ellipse([cx+dx-5,cy+dy-5,cx+dx+5,cy+dy+5],fill=(198,40,40))
        for bx in range(x+10,x+w-10,22): d.rectangle([bx,y+h-26,bx+14,y+h-6],fill=(50,55,70))
    elif kind=='shield':
        d.polygon([(cx,cy-36),(cx+30,cy-22),(cx+30,cy+12),(cx,cy+38),(cx-30,cy+12),(cx-30,cy-22)],fill=(70,140,200),outline=(255,255,255),width=3)
        d.line([cx-14,cy,cx-4,cy+12],fill=(255,255,255),width=5); d.line([cx-4,cy+12,cx+16,cy-14],fill=(255,255,255),width=5)
    elif kind=='jet':
        d.polygon([(cx-48,cy+16),(cx+10,cy-6),(cx+48,cy-26),(cx+30,cy+8),(cx+44,cy+26),(cx+6,cy+18),(cx-20,cy+30)],fill=(210,220,230))
        d.ellipse([cx+8,cy-14,cx+28,cy-2],fill=(40,90,140))
    elif kind=='coin':
        d.ellipse([cx-34,cy-34,cx+34,cy+34],fill=(245,170,40),outline=(180,110,20),width=4); T(cx,cy-20,'B',F(B,38),(120,70,10),'ma')
        d.line([cx-44,cy+38,cx+44,cy-38],fill=(198,40,40),width=5)
    elif kind=='bolt':
        d.polygon([(cx+8,cy-40),(cx-22,cy+6),(cx-2,cy+6),(cx-10,cy+40),(cx+24,cy-8),(cx+2,cy-8)],fill=(250,210,50))
    elif kind=='ship':
        d.polygon([(cx-48,cy+18),(cx+48,cy+18),(cx+34,cy+38),(cx-34,cy+38)],fill=(60,70,90)); d.rectangle([cx-30,cy-2,cx+26,cy+18],fill=(200,80,50)); d.rectangle([cx+28,cy-26,cx+40,cy+18],fill=(240,240,240))
        for dx in range(-44,50,18): d.arc([cx+dx,cy+36,cx+dx+16,cy+48],0,180,fill=(60,140,190),width=3)
    elif kind=='mine':
        d.polygon([(cx-50,cy+38),(cx-10,cy-36),(cx+18,cy+2),(cx+34,cy-20),(cx+52,cy+38)],fill=(120,95,70))
        d.polygon([(cx-16,cy+38),(cx,cy+6),(cx+16,cy+38)],fill=(30,25,20))
    elif kind=='columns':
        for dx in range(-42,46,21): d.rectangle([cx+dx-6,cy-24,cx+dx+6,cy+32],fill=(245,240,225))
        d.polygon([(cx-52,cy-24),(cx,cy-44),(cx+52,cy-24)],fill=(245,240,225)); d.rectangle([cx-52,cy+32,cx+52,cy+40],fill=(245,240,225))
    elif kind=='scale':
        d.line([cx,cy-38,cx,cy+34],fill=(240,220,160),width=5); d.line([cx-42,cy-24,cx+42,cy-24],fill=(240,220,160),width=4)
        for sgn in (-1,1):
            d.line([cx+sgn*42,cy-24,cx+sgn*30,cy+6],fill=(240,220,160),width=3); d.line([cx+sgn*42,cy-24,cx+sgn*54,cy+6],fill=(240,220,160),width=3)
            d.arc([cx+sgn*42-16,cy-2,cx+sgn*42+16,cy+20],0,180,fill=(240,220,160),width=4)
    else:
        d.ellipse([cx-30,cy-30,cx+30,cy+30],outline=(255,255,255),width=4); T(cx,cy-14,'?',F(B,30),(255,255,255),'ma')
def scene(x,y,w,h,kind,bg):
    global d
    main=d; ov=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(ov)
    _scene_raw(x,y,w,h,kind,bg)
    img.paste(ov.crop((x,y,x+w,y+h)),(x,y),ov.crop((x,y,x+w,y+h))); d=main
heroes=[
 (1,'CHINA · DISASTER','Fujian tunnel truck fire kills 26','A truck fire inside a Fujian tunnel killed 26 people.','WHY: deadliest single toll in today\u2019s pool.','CONFIRMED',(198,40,40),'fire',(60,26,22)),
 (2,'GAMBIA · ELECTION','Gambia votes; Barrow seeks 3rd term','1.15M voters, marbles as ballots, 7 candidates.','WHY: a third-term test decided by marbles.','CONFIRMED',(30,130,80),'ballot',(24,70,90)),
 (3,'UKRAINE · WAR','123 drones, 25 cruise missiles overnight','Kyiv and Kaniv hit in a Russian barrage; 4 killed.','WHY: scale of the strike, grid under pressure.','CONFIRMED',(198,40,40),'drone',(38,44,66)),
]
y=156
for n,kick,head,body,why,lab,lc,kind,bg in heroes:
    d.rounded_rectangle([16,y,656,y+168],10,fill=(252,250,242),outline=(180,170,150),width=1)
    scene(28,y+14,168,140,kind,bg)
    d.ellipse([204,y+12,236,y+44],fill=(10,44,52)); T(220,y+17,str(n),F(B,17),(255,255,255),'ma')
    T(244,y+16,kick,F(B,12),(198,40,40)); pill_r(646,y+12,lab,lc)
    yy=block(208,y+48,head,F(B,23),432,(18,24,28),27)
    yy=block(208,yy+2,body,F(S,15),432,(45,45,45),19)
    yy=block(208,yy+2,why,F(B,13),432,(10,80,90),17)
    T(208,y+142,'Source: wire / aggregator pool  ·  status pill at right',F(S,11),(120,115,100))
    y+=176
cards=[
 (4,'SAUDI · DEFENCE','Missile downed over Riyadh, 3rd night','Houthi missile intercepted.','REPORTED','shield',(30,60,100)),
 (5,'USA · MILITARY','Hasan firing squad set 1pm CST','First US military execution since 1961.','SCHEDULED','scale',(70,60,40)),
 (6,'HORMUZ · AIR','US F-16 down off Oman; pilot rescued','Ejected, picked up by drone boat; cause disputed.','CLAIM','jet',(40,90,120)),
 (7,'PAKISTAN · MINE','Reko Diq attack: 5 killed, hostages held','~24-30 hostages incl. foreigners.','REPORTED','mine',(90,70,50)),
 (8,'MARKETS · CRYPTO','Bitcoin below $50k','~$41-45k intraday range reported.','REPORTED','coin',(60,50,30)),
 (9,'UKRAINE · POWER','All-day power cuts after grid strikes','Cuts follow strikes on the grid.','CONFIRMED','bolt',(40,40,60)),
 (10,'UAE · SHIPPING','Tankers hit / on fire off Fujairah','Incidents near Hormuz reported.','REPORTED','ship',(30,80,110)),
 (11,'QATAR · DIPLOMACY','Doha Forum opens amid stalemate','Iran/US stalemate on the agenda.','REPORTED','columns',(90,60,90)),
]
cy=684
for i,(n,kick,head,body,lab,kind,bg) in enumerate(cards):
    x=16+(i%2)*324; yy=cy+(i//2)*80
    d.rounded_rectangle([x,yy,x+316,yy+74],8,fill=(252,250,242),outline=(180,170,150))
    scene(x+6,yy+6,62,62,kind,bg)
    d.ellipse([x+74,yy+6,x+96,yy+28],fill=(10,44,52)); T(x+85,yy+9,str(n),F(B,12),(255,255,255),'ma')
    T(x+100,yy+8,kick,F(B,10),(198,40,40))
    hy=block(x+74,yy+30,head,F(B,13),236,(18,24,28),15)
    # body may overflow; keep one line small if room
    if hy<yy+58: block(x+74,hy,body,F(S,11),236,(60,60,60),13)
    pill_r(x+308,yy+6,lab,(150,90,20) if lab!='CONFIRMED' else (30,130,80))
# right rail: KPI vertical (shuffled order)
d.rounded_rectangle([664,156,1008,372],10,fill=(20,24,34))
T(680,164,'KEY NUMBERS',F(B,15),(240,200,90))
kpis=[('26','Fujian tunnel deaths'),('1.15M','Gambia voters'),('123','drones overnight'),('3rd','night over Riyadh'),('1961','last US military execution'),('4','killed Kyiv / Kaniv'),('5 + ~30','Reko Diq dead + hostages')]
ky=190
for v,lab in kpis:
    T(680,ky,v,F(B,19),(255,255,255)); T(772,ky+3,lab,F(S,13),(200,210,220)); ky+=25
# map panel right-middle
d.rounded_rectangle([664,380,1008,556],10,fill=(198,222,232),outline=(140,170,190))
T(680,388,'WHERE IT HAPPENED',F(B,13),(10,44,52))
# crude world blobs
for pts in [[(690,440),(740,420),(760,460),(730,500),(700,490)],[(745,500),(775,495),(785,535),(760,545)],[(800,425),(850,415),(870,445),(830,460)],[(815,465),(855,460),(860,510),(830,525)],[(875,430),(960,425),(985,470),(930,495),(885,475)],[(930,510),(975,505),(985,535),(945,540)]]:
    d.polygon(pts,fill=(120,175,130),outline=(90,140,105))
pins=[(1,948,462),(2,722,498),(3,838,432),(4,858,466),(5,712,452),(6,884,486),(7,906,452),(10,896,472),(11,874,484)]
for n,px,py in pins:
    d.ellipse([px-9,py-9,px+9,py+9],fill=(198,40,40),outline=(255,255,255),width=2); T(px,py-7,str(n),F(B,10),(255,255,255),'ma')
T(680,538,'pins match story numbers',F(S,11),(40,70,85))
# ALSO light panel right-bottom
d.rounded_rectangle([664,564,1008,1008],10,fill=(250,244,224),outline=(190,175,140))
T(680,572,'ALSO TODAY',F(B,16),(10,44,52)); T(992,574,'12-24',F(B,12),(198,40,40),'ra')
also=[
 (12,'Farasan pier hit, light damage','REPORTED'),
 (13,'Kaniv dam hit; traffic closed','CLAIM'),
 (14,'Reko Diq: 950+ people secured','REPORTED'),
 (15,'Quantum/AI fears hit Bitcoin','REPORTED'),
 (16,'Araghchi: Iran/US stalemate','REPORTED'),
 (17,'Waltz named press secretary','REPORTED'),
 (18,'Qassem protest campaign','REPORTED'),
 (19,'Artex claim; China denies','CLAIM'),
 (20,'Sarov explosion: 5 dead','REPORTED'),
 (21,'Sarov radiation normal','REPORTED'),
 (22,'Gambia: 7 candidates','CONFIRMED'),
 (23,'Fort Hood 2009 attack killed 13','CONFIRMED'),
 (24,'Drone boat rescued F-16 pilot','REPORTED'),
]
ay=598
for n,txt,lab in also:
    d.ellipse([680,ay,702,ay+22],fill=(198,40,40)); T(691,ay+3,str(n),F(B,11),(255,255,255),'ma')
    block(708,ay+1,txt,F(B,12.5) if False else F(B,12),218,(25,28,30),14)
    T(992,ay+3,lab,F(B,9),(150,90,20) if lab!='CONFIRMED' else (30,130,80),'ra')
    ay+=27
# date check + footer inside ALSO panel bottom
d.line([680,ay+2,992,ay+2],fill=(190,175,140),width=2)
T(680,ay+8,'DATE CHECK',F(B,12),(198,40,40))
block(680,ay+26,'Bolton / US jobs -6,000 / Tunisia 23 dead = 4 Dec finals, left out of leads. Hormuz cause + Kaniv dam = CLAIM.',F(S,11),312,(60,55,45),14)
# footer left bottom under cards? cards end 684+320=1004; thin source line over ticker area instead in masthead done.
img.save('entry.png')
print('saved',img.size)
