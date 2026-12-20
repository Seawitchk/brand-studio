from PIL import Image, ImageDraw, ImageChops
import math
W,H=120,3200; S=3
cw,ch=W*S,H*S
canvas=Image.new('L',(cw,ch),0)
step=46*S; n=int(ch*0.84/step)
for k in range(n):
    t=k/n; wd=(30-14*t)*S; hh=step*1.9
    side=-1 if k%2==0 else 1
    cx=cw/2+side*wd*0.42; cy=k*step+hh/2
    def lobe(grow):
        L=Image.new('L',(int(wd*3),int(hh*1.6)),0); d=ImageDraw.Draw(L)
        bw,bh=L.size; d.ellipse((bw/2-wd/2-grow,bh/2-hh/2-grow,bw/2+wd/2+grow,bh/2+hh/2+grow),fill=255)
        L=L.rotate(side*-32,expand=True,resample=Image.BICUBIC)
        full=Image.new('L',(cw,ch),0); full.paste(L,(int(cx-L.width/2),int(cy-L.height/2))); return full
    canvas=ImageChops.subtract(canvas,lobe(2.2*S))
    canvas=ImageChops.lighter(canvas,lobe(0))
d=ImageDraw.Draw(canvas); y=n*step+step*0.6
for j,off in enumerate([-9,-3,3,9]):
    pts=[(cw/2+off*S*(1+q/260)+math.sin(q/34+j)*5*S, y+q*S) for q in range(0,int(H*0.15))]
    d.line(pts,fill=255,width=int(2.2*S))
out=Image.new('RGBA',(cw,ch),(178,75,43,0)); out.putalpha(canvas)
out=out.resize((W,H),Image.LANCZOS); out.save('flata.png')
bg=Image.new('RGBA',(W,H),(255,255,255,255)); bg.alpha_composite(out); bg=bg.convert('RGB')
Image.fromarray(__import__('numpy').hstack([__import__('numpy').asarray(bg.crop((0,0,120,800))),__import__('numpy').asarray(bg.crop((0,2400,120,3200)))])).save('fcheck.png')
