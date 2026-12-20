"""Ritar Sjöhäxans layoutgrid som SVG. Struktur lånad från Stockholms stads varumärkesmanual
(14-kolumnsomslag, 6-spaltsinlaga, 6 rader, logga i hörn), anpassad till Sjöhäxan."""
import os, sys, json
out = sys.argv[1]
LIN="#EFEADD"; SAL="#94A78E"; COP="#B24B2B"; D="#17313E"; MUT="#4A6A7C"
def svg(name, W, H, unit, m, cols, gut, rows, logo, title_row=1, braid=True, safe=None, spread=False, label=""):
    # m = dict(top,bottom,inner,outer)
    pages = 2 if spread else 1
    PW = W*pages + (6 if spread else 0)
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-4 -4 {PW+8} {H+8}" width="{(PW+8)*3 if unit=="mm" else (PW+8)/3}">']
    s.append(f'<style>text{{font-family:Karla,Arial,sans-serif;fill:{MUT}}}</style>')
    for p in range(pages):
        ox = p*(W+6)
        left = (m["outer"] if (spread and p==0) or (not spread) else m["inner"]) if spread else m["inner"]
        right = (m["inner"] if (spread and p==0) else m["outer"])
        if not spread: left, right = m["inner"], m["outer"]
        s.append(f'<rect x="{ox}" y="0" width="{W}" height="{H}" fill="{LIN}" stroke="{D}" stroke-width="{W/300}"/>')
        tw = W-left-right; th = H-m["top"]-m["bottom"]
        cw = (tw-(cols-1)*gut)/cols
        for c in range(cols):
            x = ox+left+c*(cw+gut)
            s.append(f'<rect x="{x:.2f}" y="{m["top"]}" width="{cw:.2f}" height="{th}" fill="{SAL}" fill-opacity=".28" stroke="{SAL}" stroke-width="{W/500}"/>')
        rh = th/rows
        for r in range(1,rows):
            y = m["top"]+r*rh
            s.append(f'<line x1="{ox+left}" x2="{ox+W-right}" y1="{y:.2f}" y2="{y:.2f}" stroke="{SAL}" stroke-width="{W/400}" stroke-dasharray="{W/80} {W/120}"/>')
        s.append(f'<rect x="{ox+left}" y="{m["top"]}" width="{tw:.2f}" height="{th}" fill="none" stroke="{D}" stroke-width="{W/250}"/>')
        if safe:
            st,sb = safe
            s.append(f'<rect x="{ox}" y="0" width="{W}" height="{st}" fill="{COP}" fill-opacity=".12"/><rect x="{ox}" y="{H-sb}" width="{W}" height="{sb}" fill="{COP}" fill-opacity=".12"/>')
        # rubriklinje 1/6 ner
        if title_row and not spread:
            y = m["top"]+rh
            s.append(f'<rect x="{ox+left}" y="{y-th*0.035:.2f}" width="{tw*0.66:.2f}" height="{th*0.035:.2f}" fill="{D}"/>')
        # logga i hörn
        if logo and (not spread or p==1):
            lw = logo; fr = lw/2
            lx = ox+W-right-lw; ly = m["top"]
            s.append(f'<rect x="{lx-fr:.2f}" y="{ly-fr if ly-fr>0 else 0:.2f}" width="{lw+fr:.2f}" height="{lw+fr:.2f}" fill="none" stroke="{COP}" stroke-width="{W/400}" stroke-dasharray="{W/150} {W/200}"/>')
            s.append(f'<rect x="{lx:.2f}" y="{ly:.2f}" width="{lw}" height="{lw}" fill="{D}"/>')
            s.append(f'<text x="{lx+lw/2:.2f}" y="{ly+lw*0.58:.2f}" text-anchor="middle" font-size="{lw*0.22:.2f}" style="fill:#E9F1F2">LOGGA</text>')
        # flätan i yttermarginal (vänster sida på högersida, dvs ytterkant)
        if braid:
            bx = ox + (left/2 if not spread else (left/2 if p==0 else W-right/2))
            n=int(th/(W/40))
            for k in range(n):
                y=m["top"]+k*(W/40); dx=(W/220)*(1 if k%2 else -1)
                s.append(f'<ellipse cx="{bx+dx:.2f}" cy="{y+W/80:.2f}" rx="{W/180:.2f}" ry="{W/70:.2f}" fill="{COP}" transform="rotate({30 if k%2 else -30} {bx+dx:.2f} {y+W/80:.2f})"/>')
    s.append('</svg>')
    open(os.path.join(out,name+".svg"),"w").write("\n".join(s))

F=[]
def add(id,namn,fmt,W,H,unit,m,cols,gut,rows,logo,**kw):
    svg(id,W,H,unit,m,cols,gut,rows,logo,**kw)
    F.append(dict(id=id,namn=namn,fmt=fmt,W=W,H=H,unit=unit,m=m,cols=cols,gut=gut,rows=rows,logo=logo,**{k:v for k,v in kw.items() if k in("spread","safe")}))
# A4 omslag: 14 kolumner, 12 satsyta, 1 kolumn yttermarginal per sida (15 mm)
add("a4-omslag","A4 omslag","210 × 297 mm",210,297,"mm",dict(top=20,bottom=20,inner=15,outer=15),12,0,6,30)
add("a4-inlaga","A4 inlaga, uppslag","2 × 210 × 297 mm",210,297,"mm",dict(top=20,bottom=20,inner=20,outer=15),6,4.5,6,0,spread=True,title_row=0)
add("a5-flygblad","A5 flygblad, stående","148 × 210 mm",148,210,"mm",dict(top=14,bottom=14,inner=10.5,outer=10.5),6,3,6,25)
add("a3-affisch","A3 affisch, stående","297 × 420 mm",297,420,"mm",dict(top=28,bottom=28,inner=21,outer=21),6,6,6,42)
add("a4-liggande","A4 anslag, liggande","297 × 210 mm",297,210,"mm",dict(top=15,bottom=15,inner=21,outer=21),6,4.5,6,30)
add("inlagg-4x5","Inlägg 4:5","1080 × 1350 px",1080,1350,"px",dict(top=96,bottom=96,inner=77,outer=77),6,24,6,0)
add("story-9x16","Story och reel 9:16","1080 × 1920 px",1080,1920,"px",dict(top=250,bottom=340,inner=77,outer=77),6,24,6,0,safe=(250,340))
json.dump(F,open(os.path.join(out,"layout.json"),"w"),ensure_ascii=False,indent=1)
