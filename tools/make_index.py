import markdown, os, sys, re, json
root = sys.argv[1]
def md(p):
    return markdown.markdown(open(os.path.join(root,p),encoding='utf-8').read(), extensions=['tables'])
# split README into sections by ## heading
readme = open(os.path.join(root,"README.md"),encoding='utf-8').read()
parts = re.split(r'(?m)^## ', readme)
intro = markdown.markdown(parts[0])
guide = {p.split('\n',1)[0].strip(): markdown.markdown(p.split('\n',1)[1], extensions=['tables']) for p in parts[1:]}

I = {  # simple 24px stroke icons
 'dash':'<rect x="3" y="3" width="7" height="9"/><rect x="14" y="3" width="7" height="5"/><rect x="14" y="12" width="7" height="9"/><rect x="3" y="16" width="7" height="5"/>',
 'guide':'<path d="M2 4h7a3 3 0 0 1 3 3v13a2 2 0 0 0-2-2H2z"/><path d="M22 4h-7a3 3 0 0 0-3 3v13a2 2 0 0 1 2-2h8z"/>',
 'char':'<circle cx="12" cy="9" r="5"/><path d="M7 14c-1 3-2 5-3 7M10 14.5 9 21M14 14.5l1 6.5M17 14c1 3 2 5 3 7"/><circle cx="12" cy="9" r="1"/>',
 'asset':'<rect x="3" y="3" width="18" height="18"/><circle cx="9" cy="9" r="2"/><path d="m21 15-5-5L5 21"/>',
 'icon':'<path d="M12 3 4 7v10l8 4 8-4V7z"/><path d="M12 12 4 7M12 12l8-5M12 12v9"/>',
 'tmpl':'<rect x="3" y="3" width="18" height="7"/><rect x="3" y="14" width="8" height="7"/><rect x="15" y="14" width="6" height="7"/>',
 'film':'<rect x="3" y="5" width="18" height="14"/><path d="M3 9h18M7 5l2 4M12 5l2 4M17 5l2 4"/>',
 'feed':'<path d="M4 4h12v9H8l-4 3z"/><path d="M20 9v10l-3-2h-7v-3"/>',
 'down':'<path d="M12 3v12M7 10l5 5 5-5M4 21h16"/>',
 'arrow':'<path d="M5 12h14M13 6l6 6-6 6"/>',
}
def ic(k,cls="ic"): return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[k]}</svg>'

logos = ["mark-glaciar","mark-djupvatten","mark-koppar","lockup-glaciar","lockup-djupvatten","sigill-glaciar","sigill-djupvatten"]
icons = sorted(f[:-12] for f in os.listdir(os.path.join(root,"assets/Ikoner")) if f.endswith("-glaciar.svg"))
colors = [("grund","Djupvatten, sidans grund"),("blacket","Bläcket, filmens svärta"),("salvia","Salvia, förlagets färg"),("koppar","Koppar, enda värmen"),("irrbloss","Irrbloss, ljuset bakom slöjan"),("isbla","Isblå"),("lin","Lin, papper för brev"),("text","Glaciär, text")]
hexes = dict(re.findall(r'--([a-z-]+): (#[0-9a-f]{6})', open(os.path.join(root,"tokens.css")).read().split('[data-theme="dag"]')[0]))
def tile(n): return f'<figure class="tile {"dark" if "glaciar" in n else "light"}"><img src="assets/Logos/{n}.svg" alt="{n}"><figcaption>{n}<a class="dl" href="assets/Logos/{n}.svg" download>SVG</a></figcaption></figure>'
def itile(n):
    num,name=n.split('-',1); label=name.replace('-',' ').replace('rosten','rösten').replace('varfor','varför').replace('roda','röda').replace('blacket','bläcket').replace('flodet','flödet')
    return f'<figure class="ikon"><img src="assets/Ikoner/{n}-glaciar.svg" alt=""><figcaption class="order">{num} · {label.upper()}</figcaption><span class="dls"><a href="assets/Ikoner/{n}-glaciar.svg" download>Mörk grund</a><a href="assets/Ikoner/{n}-djupvatten.svg" download>Ljus grund</a></span></figure>'

nav = [("dashboard","dash","Översikt",None),("guide","guide","Varumärkesguide","live"),("karaktarer","char","Karaktärer","pagar"),
       ("tillgangar","asset","Tillgångar","live"),("ikoner","icon","Ikonbibliotek","live"),("mallar","tmpl","Mallar","pagar"),
       ("filmer","film","Filmer","pagar"),("feedback","feed","Feedback","pagar"),("nedladdningar","down","Nedladdningar","live")]
status = {"live":'<span class="badge live">Live</span>',"pagar":'<span class="badge pagar">Pågår</span>'}

BF=[("Djupvatten","#17313E",None,"Grunden"),("Stålblå","#5E86A0","#A6BCCB","Mörkare blå"),("Isblå","#8FBFD0","#C1DCE5","Huvudaccent"),("Irrbloss","#D7EEF4",None,"Flamkärnan"),("Glaciärdimma","#E9F1F2",None,"Ljus bakgrund"),("Tång / salvia","#94A78E","#C4CFC1","Förlag"),("Lin / sand","#E4DDC8","#EFEADD","Varm neutral"),("Havsros","#E7A9A0","#F2D0CB","Den rosa tonen"),("Koppar, flätan","#B24B2B",None,"Den enda värmen")]
FASER=[("Förlag","Magi","#94A78E","#94A78E / #C4CFC1",False),("Friskvård","Älskar","#8FBFD0","#8FBFD0 / #C1DCE5",False),("Ledarskap","Strategi","#B24B2B","#B24B2B",True)]
FRAGOR=["Brödtextsnitt för böckerna (Helvetica är tung i en roman)","Logoregler: varianter, frizon, minsta storlek, placering","Loggan i svart som ett sigill, eller i djupvatten och irrbloss","Kontrasttabell för paletten","Avsändarlogik för imprints och heteronymer"]
NASTA=["Scanna in ikonskisserna och Sjöhäxan i lager","Ladda upp juli-skisserna och badgen med oljekannan","Bestäm brödtextsnitt och logoregler","Kolla Affinity innan köp","Bygga mallarna, en i taget"]
MALLAR=[("Bokinlaga","prosa"),("Fotobok","helsida, bild + bildtext, uppslag"),("Omslag","fram, rygg, bak"),("Kortlekar","format, baksidor, återkommande mönster"),("Vykort",""),("Reel- och inläggskort",""),("Coachingblad","ABCD"),("Funnel för bokcoaching",""),("Guidade turer","")]
VANTAR=[("Häxhattsloggan","Sjöhäxan / Communications"),("Badgen med oljekannan","och juli-skisserna: Kronflamman, Spiran, Förlagssigillet"),("Ikonskisser för hand","bläckfisken i rörelse, sjöhäxan som drar på munnen")]
PINFO={"mystical-stockholm":'''<div class="idea"><p class="order">IDÉSKISS · DECEMBER 2026 · ALLT ÄR ÖPPET</p><h2 class="flat">Seawitch Cards: Stockholms dolda lek</h2><p>En kortlek med 52 kort och 2 jokrar, med Stockholmsmotiv som Janna själv har fotat. Den ska säljas som souvenir, till exempel på Arlanda. Varje kort har en QR-kod som leder till sjohaxan.se, där det finns mer om motivet: historia, arkitektur, folktro och vad man kan se på plats.</p>
<p><strong>Känsla.</strong> Mystisk men inte ockult. Vardagliga motiv, som köttbullar med lingon, en björk eller en rönn, får en skruv genom folktro, symbolik och arketyper. Detaljen före helheten: lejonen vid slottet i stället för hela slottet. Det som skiljer leken från andra är linsen, inte valet av platser.</p>
<p><strong>Struktur.</strong> Spader är makt och sten, hjärter mat och folkliv, ruter handel och hantverk och klöver natur och växter. De klädda korten är monument och gestalter, och jokrarna står för det dolda, som häxan och kulverten.</p>
<p><strong>Baksidan</strong> lockar i hyllan. Den ska vara dekorativ på avstånd och dölja något mer på nära håll, till exempel runor, vågor, rötter eller en karta. Den är Sjöhäxans signatur.</p>
<p><strong>Kopplingar.</strong> Leken och de guidade vandringarna kan sälja varandra. Formatet kan återkomma på nya platser, som Flemingsberg, eller på teman som häxor och resor. QR-koden kan på sikt ge ljud med Jannas röst, så att varje kort blir en minivandring.</p>
<p><a class="knapp2" href="#m-kortlek">Till kortleksmallen</a></p></div>'''}
IMPRINTS=[
 ("forlagsbyran","Förlagsbyrån","#94A78E","Salvia · Mystery","Pågår","Utgivning och tjänster kring böcker.",
  [("Inhouse","Den egna utgivningen. Varje projekt har en egen mapp.",["Sotare!","Stockholms Erotiska Själ","Vaktmästarna","Kay Coquette"]),
   ("Tjänster","Bokcoaching och spökskrivning, med antagning.",["Bokcoaching (bläckfisken, åtta armar)","Spökskrivare: Du berättar, jag skriver"])],
  ["Bokinlaga (prosa)","Fotobok","Omslag: fram, rygg, bak","PR-film","Lektionsmaterial","Coachingblad (ABCD)","Funnel för bokcoaching","Antagningskort"]),
 ("mystical-travels","Mystical Travels","#5E86A0","Stålblå · förslag","Planerad","Det esoteriska skrivandet och Stockholms mystik.",
  [("Projekt","Varje projekt har en egen mapp.",["Mystical Stockholm","Mystical Flemingsberg","Yggdrasil"]),("Format","Esoteriska texter, lekar och upplevelser.",["Substack-poster","Tarotlekar och kortlekar","Guidade turer"])],
  ["Substack-post och omslagsbild","Kortlek: format, baksida, mönster","Tarotkort","Vykort","Reel- och inläggskort","Guidade turer"]),
 ("healing","Healing","#8FBFD0","Isblå · Loves","Senare","Massage och läkning. Vi fokuserar på den sist.",
  [("Behandlingar","",["Massage"])],
  ["Bokningssida","Prislista","Presentkort"]),
]
import unicodedata
def slug(t): return re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',t.lower()).encode('ascii','ignore').decode()).strip('-')
PROJEKT={"forlagsbyran":["Sotare!","Stockholms Erotiska Själ","Vaktmästarna","Kay Coquette"],"mystical-travels":["Mystical Stockholm","Mystical Flemingsberg","Yggdrasil"]}
LAYOUTS=json.load(open(os.path.join(root,"mallar/layout/layout.json"),encoding="utf-8"))
def layout_card(f):
    u=f["unit"]; m=f["m"]; W,H=f["W"],f["H"]
    tw=W-m["inner"]-m["outer"]; th=H-m["top"]-m["bottom"]
    cw=(tw-(f["cols"]-1)*f["gut"])/f["cols"]
    fmt=lambda v: (f"{v:g}".replace(".",",")+" "+u)
    rows=[("Format",f["fmt"]),("Marginaler",f"topp {fmt(m['top'])} · botten {fmt(m['bottom'])} · {"inner" if f.get("spread") else "vänster"} {fmt(m['inner'])} · {"ytter" if f.get("spread") else "höger"} {fmt(m['outer'])}"),("Satsyta",f"{tw:g} × {th:g} {u}".replace(".",",")),("Grid",f"{f['cols']} spalter à {cw:.1f} {u}, mellanrum {fmt(f['gut'])}, {f['rows']} rader".replace(".",",") if f['gut'] else f"{f['cols']} kolumner à {cw:.1f} {u}, {f['rows']} rader".replace(".",","))]
    if f["logo"]: rows.append(("Logga",f"uppe till höger, bredd {fmt(f['logo'])}, frizon {fmt(f['logo']/2)}"))
    if f.get("safe"): rows.append(("Säkra zoner",f"håll text borta från översta {f['safe'][0]} px och nedersta {f['safe'][1]} px"))
    return f'<figure class="lay"><img src="mallar/layout/{f["id"]}.svg" alt="{f["namn"]}"><figcaption><h3>{f["namn"]}</h3><table class="mini">{"".join(f"<tr><th>{a}</th><td>{b}</td></tr>" for a,b in rows)}</table><a class="dl" href="mallar/layout/{f["id"]}.svg" download>LADDA NER SVG</a></figcaption></figure>'
cards = [
 ("guide","guide","Varumärkesguide","Färger, loggor, typografi, röst och ton, och regler för hur allt används.","9 färger, skarp och pastell · 3 typsnitt","Blue Flame, de tre faserna, mönsterprincipen och öppna frågor."),
 ("karaktarer","char","Karaktärer","Bläckfisken och Sjöhäxan: märke, lägen, uttryck och delar för dockanimation.","1 karaktär · 3 lägen","Ny figur där Sjöhäxan och bläckfisken slås ihop är på skissbordet. Janna skannar in delarna."),
 ("tillgangar","asset","Tillgångar","Alla loggor och bilder med format och användning.",f"{len(logos)} loggor · 3 väntar","Häxhattsloggan, badgen och handskisserna väntar på uppladdning."),
 ("mallar","tmpl","Mallar","Grundmall plus accent: bokinlaga, fotobok, omslag, kortlekar, vykort, inläggskort och coachingblad.","18 mallar · 4 klara","Varje mall är ett eget litet projekt med varianter och storlekar."),
 ("filmer","film","Filmer","PR-filmen om processen och antagningen: animerad version och manus.","1 film · 64 s","Animerad förhandsvisning finns. Inspelad version med röst kommer."),
 ("nedladdningar","down","Nedladdningar","Färdiga filer i rätt format: SVG, färgkoder och tokens.",f"{len(logos)+len(icons)*2+2} filer","Loggor, ikoner, tokens.css och tokens.json."),
]
def card(id,k,t,d,meta,note):
    st = dict((a,s) for a,_,_,s in nav)[id]
    return f'''<a class="card" href="#{id}"><div class="ctop"><span class="cic">{ic(k)}</span>{status[st]}</div><h3>{t}</h3><p>{d}</p><div class="cfoot"><strong>{meta}</strong>{ic("arrow","arr")}</div><p class="note">{note}</p></a>'''

def iframe(c,h): return f'<iframe src="components/{c}/preview.html" style="height:{h}px" title="{c}" loading="lazy"></iframe>'

sections = {}
def imp_card(id,name,col,acc,st,desc,groups,mallar):
    return f'<a class="imp" href="#{id}" style="--acc:{col}"><span class="impbar"></span><h3>{name}</h3><p>{desc}</p><span class="order">{acc} · {st}</span></a>'
arkitektur = f'''<div class="ark"><div class="arktop"><span class="order">PARAPLY</span><strong>Sjöhäxan Communications</strong></div><div class="imps">{"".join(imp_card(*i) for i in IMPRINTS)}</div></div>'''
for id,name,col,acc,st,desc,groups,mallar in IMPRINTS:
    projs=PROJEKT.get(id,[])
    gh="".join(f'<div class="impgrp"><h3>{g}</h3>{f"<p>{d}</p>" if d else ""}<ul>{"".join((f'<li><a class="plink" href="#p-{slug(x)}">{x}</a></li>' if x in projs else f"<li>{x}</li>") for x in xs)}</ul></div>' for g,d,xs in groups)
    projs=PROJEKT.get(id,[])
    for pr in projs:
        sections["p-"+slug(pr)]=f'''<div style="--acc:{col}"><p class="order"><a href="#{id}" class="crumb">{name.upper()}</a> · PROJEKT</p><h1 class="imph1">{pr}</h1><p class="lead">Projektets mapp. Här samlas scorecard, grafik och mallar för projektet.</p>{PINFO.get(slug(pr),"")}
<div class="impgrps"><div class="impgrp"><h3>Scorecard</h3><p>Verkets själ: idealläsare, ton, grafisk profil med mera.</p><p><a class="knapp2" href="mallar/sjohaxan-scorecard.docx" download>Ladda ner mallen</a></p></div>
<div class="impgrp"><h3>Grafik</h3><p>Accentfärg, mönster, symboler och omslag.</p><p class="tomt">Tomt än</p></div>
<div class="impgrp"><h3>Mallar</h3><p>Projektets egna versioner av Sjöhäxans mallar.</p><p class="tomt">Tomt än</p></div>
<div class="impgrp"><h3>Filer</h3><p>Skisser, bilder och manusutdrag.</p><p class="tomt">Tomt än</p></div></div></div>'''
    sections[id]=f'''<div style="--acc:{col}"><p class="order">SJÖHÄXAN COMMUNICATIONS · IMPRINT</p><h1 class="imph1">{name}</h1><p class="lead">{desc}</p>
<div class="accent"><span></span><div><strong>Accentfärg: {acc}</strong><p>Samma ryggrad som resten av Sjöhäxan: typografi, marginaler och avsändare. Accenten skiljer imprinten åt.</p></div></div>
<h2>Innehåll</h2><div class="impgrps">{gh}</div>
<h2>Mallar</h2><table class="mini">{"".join(f'<tr><td>{m}</td><td><span class="badge plan">Planerad</span></td></tr>' for m in mallar)}</table></div>'''

sections["dashboard"] = f'''<h1>Arbetsyta</h1><p class="lead">Sjöhäxan Communications · utkast v1. Grunden för allt eget skapande: färdiga mallar så att det bara blir att göra.</p><h2>Arkitektur</h2>{arkitektur}<h2>Brand studion</h2><div class="cards">{"".join(card(*c) for c in cards)}</div>
<div class="panels"><div class="panel"><h3>Nästa steg</h3><ul class="check">{"".join(f"<li>{x}</li>" for x in NASTA)}</ul></div><div class="panel"><h3>Öppna frågor</h3><ul class="check q">{"".join(f"<li>{q}</li>" for q in FRAGOR)}</ul></div></div>'''
sections["guide"] = f'''<h1>Varumärkesguide</h1><div class="text">{intro}</div>
<h2>Färger</h2><p class="lead">The Blue Flame of the North. Isblått, djupt vatten och en enda värme: kopparn i flätan. Övre raden skarp, nedre pastell.</p>
<div class="band">{"".join(f'<div class="bcol"><span class="bs" style="background:{sk}"></span><span class="bp" style="background:{pa or sk}"></span></div>' for n,sk,pa,d in BF)}</div>
<div class="bandlbl">{"".join(f'<div><strong>{n}</strong><code>{sk}</code><code>{pa or "ett läge"}</code><small>{d}</small></div>' for n,sk,pa,d in BF)}</div>
<h2>De tre faserna</h2><p class="lead">Accentfärger för imprints och områden.</p>
<div class="band fas">{"".join(f'<div class="fcol" style="background:{h};color:{"#E9F1F2" if dk else "#17313E"}"><span class="order" style="color:inherit">{k}</span><span class="ft">{t}</span><code style="color:inherit">{hx}</code></div>' for k,t,h,hx,dk in FASER)}</div>
<h2>Användning på webben</h2><div class="band tok">{"".join(f'<div class="tcol" style="background:var(--{c})" title="--{c}"></div>' for c,d in colors)}</div>
<div class="bandlbl tok">{"".join(f'<div><strong>{d}</strong><code>--{c}</code></div>' for c,d in colors)}</div>
<h2>Typografi</h2><div class="typo"><p class="display-l">Bodoni Moda · Slöjan</p><p class="brod">Karla för all löptext. En tanke per mening. Hellre en fråga än ett påstående.</p><p class="order-stor">IBM PLEX MONO · ORDERN</p></div>
{"".join(f'<h2>{h}</h2><div class="text">{b}</div>' for h,b in guide.items() if h not in ("Antagningen","Film"))}
<h2>Principer</h2><div class="text"><p><strong>Grundmall plus accent.</strong> Samma ryggrad i allt: typografi, marginaler, förlagsnamnets placering och bildbeskärning. Varje berättelse eller lek får en egen accentfärg eller textur ur paletten. Böckerna blir syskon, inte kopior.</p><p><strong>Mönsterprincipen.</strong> En modul i flera skalor, inspirerad av girih-kakel i Isfahan och livets blomma. En bricka med kvartscirklar i hörnen bildar hela blommor där fyra brickor möts. Samma bricka blir kortbaksida, försättsblad, vägg och reel-bakgrund. Variera med mittsymbol per serie, accentfärg per lek eller bok, och ram eller ingen ram. Modulen blir starkast om den kommer ur Jannas egna skisser.</p><p><strong>Mönstret som signatur.</strong> Det knyter ihop kronbladen, kvadraten och livets blomma och kan bära profilen utan att loggan behövs överallt.</p><p><strong>Brand soul: kvicksilvrig.</strong> Lås inte fast den. Det enda som är låst är loggans regler.</p><p><strong>Avsändare.</strong> Sjöhäxan är paraplyet. Förlagsbyrån, imprints och heteronymer bär Sjöhäxan som avsändare.</p></div>
<h2>Öppna frågor</h2><ul class="kommer">{"".join(f"<li>{q}</li>" for q in FRAGOR)}</ul>'''
sections["karaktarer"] = f'''<h1>Karaktärer</h1><p class="lead">Varumärkets figurer, deras lägen och uttryck.</p>
<div class="char"><div class="charimg"><img src="assets/Logos/mark-glaciar.svg" alt="Bläckfisken"></div><div><h2 class="flat">Bläckfisken</h2>{status["live"]}<p>Märket. Kryper ihop, sträcker ut åtta armar och skjuter iväg som en raket.</p><table class="mini"><tr><th>Läge</th><th>Betydelse</th></tr><tr><td>Ihopkrupen</td><td>Osäker, bär på något</td></tr><tr><td>Utsträckt</td><td>Utvecklad, åtta armar = åtta steg</td></tr><tr><td>Raketen</td><td>Iväg, boken ges vidare</td></tr></table></div></div>
<div class="char"><div class="charimg tom">Skiss<br>kommer</div><div><h2 class="flat">Sjöhäxan</h2>{status["pagar"]}<p>Sjöhäxan och bläckfisken i en figur: sex armar som kjol, två armar fria. En sträng och magisk lärarinna som pekar med båtshaken. Delarna skannas in i lager för dockanimation, med uttryck och symboler: sjöstjärna, hjärtmussla, båtshake med ål, öronmanet.</p></div></div>'''
sections["tillgangar"] = f'''<h1>Tillgångar</h1><p class="lead">Loggor och bilder. Välj glaciär på mörk grund, djupvatten på ljus.</p>
<h2>Sjöhäxan Communications {status["pagar"]}</h2><p class="dampad">Häxhattsloggan, utkast. Signum: den långa röda flätan.</p><div class="grid">{"".join(f'<figure class="tile {c}"><img src="assets/Sjohaxan/{n}.png" alt="{n}"><figcaption>{n}<a class="dl" href="assets/Sjohaxan/{n}.png" download>PNG</a></figcaption></figure>' for n,c in [("logga-utkast-djupvatten","light"),("logga-utkast-glaciar","dark")])}<figure class="tile light"><img src="assets/Sjohaxan/flatan.png" alt="Flätan"><figcaption>flätan<a class="dl" href="assets/Sjohaxan/flatan.png" download>PNG</a></figcaption></figure></div>
<h2>Förlagsbyrån</h2><div class="text">{guide.get("Loggor","")}</div><div class="grid">{"".join(tile(n) for n in logos)}</div>
<h2>Väntar på uppladdning</h2><table class="mini">{"".join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in VANTAR)}</table>
<h2>Filmbild</h2><img class="still" src="film-stillbild.png" alt="Stillbild ur PR-filmen">'''
sections["ikoner"] = f'''<h1>Ikonbibliotek</h1><p class="lead">Åtta linjeikoner, en per arm.</p><div class="grid">{"".join(itile(n) for n in icons)}</div><div class="text">{guide.get("Ikoner","")}</div>'''
SC_HTML=f'''<div class="docmall"><img src="mallar/scorecard-forhand-1.png" alt="Scorecard, första sidan"><div><p><strong>Gemensam mall för alla projekt och imprints.</strong> Sju frågor om verkets själ: idealläsaren, ton, grafisk profil, kreativ konstellation, mötesplatser, spridning och kreativ näring. Flätan i koppar löper längs vänsterkanten på varje sida.</p><p class="dampad">Word-fil, A4. Typsnitt: Bodoni Moda och Karla (gratis från Google Fonts).</p><p><a class="knapp" href="mallar/sjohaxan-scorecard.docx" download>Ladda ner (svenska)</a> <a class="knapp2" href="mallar/sjohaxan-scorecard-en.docx" download>English</a></p></div></div>
'''
LAY_HTML=f'''<p class="lead">Gridet för allt tryck och alla inlägg. Strukturen är lånad från Stockholms stads varumärkesmanual: 14 kolumner på omslag, 6 spalter i inlagan, 6 rader och loggan i ett hörn. Formen är Sjöhäxans, med flätan i yttermarginalen.</p>
<div class="layouts">{"".join(layout_card(f) for f in LAYOUTS)}</div>
<div class="text"><h3>Regler</h3><ul><li><strong>Rubriken</strong> står en sjättedel ner på omslaget, alltså på första raden.</li><li><strong>Loggan</strong> står alltid i ett hörn, oftast uppe till höger. Står rubriken i nedre tredjedelen flyttas loggan upp till vänster. Frizonen är minst halva loggans bredd, även mot kanten. Minsta bredd är 25 mm.</li><li><strong>Text</strong> läggs aldrig över alla sex spalter. Brödtext löper över fyra eller fem spalter, och den sjätte blir bildspalt eller marginalia.</li><li><strong>Brödtext:</strong> Karla 11/13,5 pt i en spalt. 10/12 pt när sidan har bildspalt.</li><li><strong>Bilder</strong> placeras fritt men följer gridet.</li><li><strong>Flätan</strong> löper i yttermarginalen och aldrig in i satsytan.</li><li><strong>Inlägg:</strong> loggan ligger inte i omslagsbilder, eftersom de beskärs olika i mobil och dator. Profilbilden bär märket. Håll text inom satsytan i stories, utanför de kopparmarkerade zonerna.</li></ul></div>
'''
OM_HTML=f'''{iframe("Cover",300)}
'''
ANT_HTML=f'''{iframe("Antagning",560)}<div class="text">{guide.get("Antagningen","")}</div>
'''
stlbl_plan='<span class="badge plan">Idéskiss</span>'
def kort_fram():
    W,H,b=63,88,3; sc=3
    z=f'<svg viewBox="{-b-2} {-b-2} {W+2*b+4} {H+2*b+4}" width="{(W+2*b+4)*sc}" height="{(H+2*b+4)*sc}" font-family="Karla,Arial" >'
    z+=f'<rect x="{-b}" y="{-b}" width="{W+2*b}" height="{H+2*b}" fill="#B24B2B" fill-opacity=".15"/>'
    z+=f'<rect width="{W}" height="{H}" rx="3.5" fill="#EFEADD" stroke="#17313E" stroke-width=".4"/>'
    z+=f'<rect x="4" y="4" width="{W-8}" height="{H-8}" fill="none" stroke="#94A78E" stroke-width=".3" stroke-dasharray="1.2 .8"/>'
    z+=f'<rect x="9" y="12" width="{W-18}" height="46" fill="#94A78E" fill-opacity=".45"/><text x="{W/2}" y="36" font-size="3.4" text-anchor="middle" fill="#17313E">Foto (detalj)</text>'
    z+=f'<text x="6" y="10" font-size="5" fill="#17313E" font-family="Bodoni Moda,Georgia">K</text><text x="6" y="14.5" font-size="3.6" fill="#B24B2B">♠</text>'
    z+=f'<text x="9" y="64" font-size="3.4" fill="#17313E" font-family="Bodoni Moda,Georgia">Lejonen vid slottet</text><text x="9" y="68.5" font-size="2.3" fill="#4A6A7C">MAKT OCH STEN</text>'
    z+=f'<rect x="{W-20}" y="{H-20}" width="14" height="14" fill="#17313E"/><text x="{W-13}" y="{H-12}" font-size="2.6" text-anchor="middle" fill="#E9F1F2">QR</text>'
    return z+'</svg>'
def kort_bak():
    W,H,b=63,88,3; sc=3; t=10.5
    z=f'<svg viewBox="{-b-2} {-b-2} {W+2*b+4} {H+2*b+4}" width="{(W+2*b+4)*sc}" height="{(H+2*b+4)*sc}"><defs><clipPath id="kc"><rect width="{W}" height="{H}" rx="3.5"/></clipPath>'
    z+=f'<pattern id="bricka" width="{t}" height="{t}" patternUnits="userSpaceOnUse"><rect width="{t}" height="{t}" fill="#17313E"/>'
    for cx,cy in [(0,0),(t,0),(0,t),(t,t)]:
        z+=f'<circle cx="{cx}" cy="{cy}" r="{t/2}" fill="none" stroke="#94A78E" stroke-width=".35"/><circle cx="{cx}" cy="{cy}" r="{t/4}" fill="none" stroke="#B24B2B" stroke-width=".3"/>'
    z+=f'<circle cx="{t/2}" cy="{t/2}" r=".8" fill="#D7EEF4"/></pattern></defs>'
    z+=f'<rect x="{-b}" y="{-b}" width="{W+2*b}" height="{H+2*b}" fill="#B24B2B" fill-opacity=".15"/>'
    z+=f'<g clip-path="url(#kc)"><rect x="{-b}" y="{-b}" width="{W+2*b}" height="{H+2*b}" fill="url(#bricka)"/><rect x="5" y="5" width="{W-10}" height="{H-10}" fill="none" stroke="#B24B2B" stroke-width=".5"/></g>'
    z+=f'<rect width="{W}" height="{H}" rx="3.5" fill="none" stroke="#17313E" stroke-width=".4"/>'
    return z+'</svg>'
KORT_HTML=f'''<h2>Kortets delar</h2><div class="kortpar"><figure>{kort_fram()}<figcaption><strong>Framsida</strong><small>Hörnindex, fotot som detalj, titel och tema, QR-yta 14 × 14 mm nere till höger. Text inom 4 mm från kanten.</small></figcaption></figure><figure>{kort_bak()}<figcaption><strong>Baksida</strong><small>Mönsterbrickan: kvartscirklar i hörnen bildar hela blommor där fyra brickor möts. Dekorativ på avstånd, något dolt på nära håll. Samma bricka i alla lekar, accentfärgen byts.</small></figcaption></figure></div>
<p class="dampad" style="font-size:14px">Kopparfärgad kant: 3 mm utfall för tryck. Hörnradie 3,5 mm. Baksidan är en skiss tills Jannas egen bricka finns.</p>
<h2>Exempel: Seawitch Cards {stlbl_plan}</h2><p>Stockholms dolda lek (arbetsnamn), i projektet <a class="plink" href="#p-mystical-stockholm">Mystical Stockholm</a>. 52 kort och 2 jokrar.</p>
<table class="mini vanster"><tr><th>Färg</th><th>Tema</th></tr><tr><td>♠ Spader</td><td>Makt och sten</td></tr><tr><td>♥ Hjärter</td><td>Mat och folkliv</td></tr><tr><td>♦ Ruter</td><td>Handel och hantverk</td></tr><tr><td>♣ Klöver</td><td>Natur och växter</td></tr><tr><td>Klädda kort</td><td>Monument och gestalter, till exempel Stockholms slott som spader kung</td></tr><tr><td>Jokrar</td><td>Det dolda, till exempel häxan och kulverten</td></tr></table>'''
SOME={
 "substack":[("Delningsbild","1200 × 630 px",1200,630,(0,0,0,0),"Rubrik i mitten, läsbar i liten storlek."),("Mejlbanner","1100 × 220 px",1100,220,(0,0,0,0),"Ordbilden centrerad."),("Publikationslogga","256 × 256 px",256,256,(0,0,0,0),"Märket, transparent bakgrund."),("Ordbild","1344 × 256 px",1344,256,(0,0,0,0),"Namnet ska gå att läsa när det krymps."),("Omslagsbild","600 × 600 px",600,600,(0,0,0,0),"Mönsterbrickan med accentfärg.")],
 "linkedin":[("Inlägg stående","1080 × 1350 px",1080,1350,(0,0,0,0),"Bästa formatet i flödet."),("Inlägg kvadrat","1080 × 1080 px",1080,1080,(0,0,0,0),""),("Profilbanner","1584 × 396 px",1584,396,(0,0,0,500),"Profilbilden täcker nedre vänstra delen. Ingen logga i bannern."),("Profilbild","400 × 400 px",400,400,(0,0,0,0),"Märket eller porträtt.")],
 "tiktok":[("Film","1080 × 1920 px",1080,1920,(160,420,0,140),"Håll text borta från toppen, botten och högerkanten där knapparna ligger."),("Omslagsbild","1080 × 1920 px",1080,1920,(160,420,0,140),"Titeln mitt i bild."),("Profilbild","200 × 200 px",200,200,(0,0,0,0),"Märket.")],
 "instagram":[("Inlägg stående","1080 × 1350 px",1080,1350,(0,0,0,0),"Standard i flödet."),("Inlägg kvadrat","1080 × 1080 px",1080,1080,(0,0,0,0),""),("Story och reel","1080 × 1920 px",1080,1920,(310,310,0,0),"Ingen text eller logga i översta och nedersta 310 px."),("Profilbild","320 × 320 px",320,320,(0,0,0,0),"Beskärs till en cirkel. Märket.")],
}
def frame(W,H,safe):
    t,b,l,r=safe; m=W/14
    sc=150/max(W,H); w,h=W*sc,H*sc
    z=""
    if t: z+=f'<rect x="0" y="0" width="{w:.1f}" height="{t*sc:.1f}" fill="#B24B2B" fill-opacity=".25"/>'
    if b: z+=f'<rect x="0" y="{h-b*sc:.1f}" width="{w:.1f}" height="{b*sc:.1f}" fill="#B24B2B" fill-opacity=".25"/>'
    if r: z+=f'<rect x="{w-r*sc:.1f}" y="0" width="{r*sc:.1f}" height="{h:.1f}" fill="#B24B2B" fill-opacity=".25"/>'
    if l: z+=f'<rect x="0" y="{h-l*sc*0.6:.1f}" width="{l*sc:.1f}" height="{l*sc*0.6:.1f}" fill="#B24B2B" fill-opacity=".25"/>'
    cols="".join(f'<line x1="{m*sc+i*(w-2*m*sc)/6:.1f}" x2="{m*sc+i*(w-2*m*sc)/6:.1f}" y1="{m*sc:.1f}" y2="{h-m*sc:.1f}" stroke="#94A78E" stroke-width=".6"/>' for i in range(7))
    return f'<svg viewBox="-2 -2 {w+4:.1f} {h+4:.1f}" width="{w+4:.0f}" height="{h+4:.0f}"><rect width="{w:.1f}" height="{h:.1f}" fill="#EFEADD"/>{z}{cols}<rect width="{w:.1f}" height="{h:.1f}" fill="none" stroke="#17313E"/></svg>'
def some_html(k):
    return '<h2>Format</h2><div class="someg">'+"".join(f'<figure class="somef">{frame(W,H,sf)}<figcaption><strong>{n}</strong><code>{d}</code><small>{t}</small></figcaption></figure>' for n,d,W,H,sf,t in SOME[k])+'</div><p class="dampad" style="font-size:14px">Kopparfärgade zoner täcks av appens knappar och text. Måtten kontrollerades i december 2026 och plattformarna ändrar dem ibland.</p>'
SOME_HTML='<h2>Kanaler</h2><div class="cards">'+"".join(f'<a class="card" href="#m-{k}"><h3>{n}</h3><p>{d}</p><div class="cfoot"><strong>{len(SOME[k])} format</strong>{ic("arrow","arr")}</div></a>' for k,n,d in [("substack","Substack","Basen för det långa skrivandet."),("linkedin","LinkedIn","Ledare och näringsliv."),("tiktok","TikTok","Korta filmer."),("instagram","Instagram","Bild och reels.")])+'</div><div class="text"><h3>Gemensamt för alla kanaler</h3><ul><li>Profilbilden bär märket. Loggan läggs inte i omslagsbilder eller banners, eftersom de beskärs olika i mobil och dator.</li><li>Samma 6-spaltsgrid som i trycket, med marginaler på en fjortondel av bredden.</li><li>Accentfärg efter imprint: salvia för Förlagsbyrån, stålblå för Mystical Travels och isblå för Healing.</li><li>Facebook är aktivt bortvalt.</li></ul></div>'
MT=[
 ("scorecard","Scorecard","live","Gemensam mall för alla projekt: verkets själ i sju frågor.",["Svenska och engelska","Word, A4"],["Alla projekt och imprints"],SC_HTML),
 ("layoutgrid","Layoutgrid","pagar","Grid, satsytor och marginaler för tryck och inlägg. Grunden som alla andra mallar står på.",["A4 omslag och inlaga","A5 flygblad","A3 affisch","A4 liggande","Inlägg 4:5","Story 9:16"],["Alla mallar"],LAY_HTML),
 ("kortlek","Kortlek","pagar","Lekar med återkommande baksida. Samma mönster, olika färg per lek. Formatet kan återkomma på nya platser och teman.",["Pokerformat 63 × 88 mm, 52 kort + 2 jokrar","Tarotformat 70 × 120 mm","Miniformat 44 × 63 mm","Baksida: mönsterbrickan, accentfärg per lek","Framsida: foto, index, titel, tema och QR-kod till sjohaxan.se"],["Mystical Stockholm","Mystical Flemingsberg","Yggdrasil"],KORT_HTML),
 ("bokinlaga","Bokinlaga","plan","Prosa. Samma ryggrad i alla böcker: typografi, marginaler, kapitelstart och förlagsnamn.",["Format bestäms med tryckeriet (till exempel Publit)","Kapitelstart","Försättsblad och titelsida","Tryckort och kolofon"],["Sotare!","Stockholms Erotiska Själ","Vaktmästarna","Kay Coquette"],""),
 ("bokomslag","Bokomslag","plan","Fram, rygg och bak. Accentfärg och textur per bok, förlagets namn på samma plats.",["Framsida","Rygg (bredd efter sidantal)","Baksida med baksidestext"],["Sotare!","Stockholms Erotiska Själ","Vaktmästarna","Kay Coquette"],""),
 ("fotobok","Fotobok","plan","Bild i centrum: helsida, bild med bildtext och uppslag.",["Helsidesbild","Bild + bildtext","Uppslag"],["Mystical Stockholm","Sotare!"],""),
 ("vykort","Vykort","plan","A6 med bild eller mönster på framsidan och skrivyta på baksidan.",["A6, 148 × 105 mm","Stående och liggande"],["Mystical Stockholm","Mystical Flemingsberg"],""),
 ("social-media","Social media","pagar","Mallar per kanal: Substack, LinkedIn, TikTok och Instagram. Facebook är aktivt bortvalt.",["Substack","LinkedIn","TikTok","Instagram"],["Alla imprints"],SOME_HTML),
 ("substack","Substack","plan","Basen för det långa skrivandet. Seawitch och Mystical Travels.",[f"{a}: {b}" for a,b,*_ in SOME["substack"]],["Mystical Travels","Förlagsbyrån"],some_html("substack")),
 ("linkedin","LinkedIn","plan","Spridning mot ledare och näringsliv. Förlagsbyråns tjänster.",[f"{a}: {b}" for a,b,*_ in SOME["linkedin"]],["Förlagsbyrån: Bokcoaching","Spökskrivare"],some_html("linkedin")),
 ("tiktok","TikTok","plan","Korta filmer: processen, skrivandet och Stockholms mystik.",[f"{a}: {b}" for a,b,*_ in SOME["tiktok"]],["Mystical Stockholm","Mystical Flemingsberg"],some_html("tiktok")),
 ("instagram","Instagram","plan","Bild och reels. Mönstret och färgerna bär profilen.",[f"{a}: {b}" for a,b,*_ in SOME["instagram"]],["Alla imprints"],some_html("instagram")),
 ("coachingblad","Coachingblad","plan","ABCD-blad för coachingsamtal.",["A4, Word","Ifyllbart"],["Förlagsbyrån: Bokcoaching"],""),
 ("lektionsmaterial","Lektionsmaterial","plan","Material för bokcoachingen: de åtta armarna som moduler.",["Lektionsblad","Övningar","Presentation"],["Förlagsbyrån: Bokcoaching","Spökskrivare"],""),
 ("funnel","Funnel för bokcoaching","plan","Vägen från första kontakt till antagning.",["Landningssida","Ansökan","Antagningsbesked"],["Förlagsbyrån: Bokcoaching"],""),
 ("antagningskort","Antagningskortet","live","Frågan, kraven och nejen, med sigillet.",["Följer temat (mörkt och ljust)"],["Förlagsbyrån: Bokcoaching"],ANT_HTML),
 ("omslag-forlagsbyran","Omslag Förlagsbyrån","live","Titelkort för Förlagsbyrån i webb och film.",["960 × 300"],["Förlagsbyrån"],OM_HTML),
 ("guidade-turer","Guidade turer","plan","Material till turerna: karta, program och biljett.",["Karta","Program","Biljett"],["Mystical Stockholm","Mystical Flemingsberg"],""),
]
stlbl_plan='<span class="badge plan">Idéskiss</span>'
stlbl={"live":status["live"],"pagar":status["pagar"],"plan":'<span class="badge plan">Planerad</span>'}
def mallkort(sl,n,st,d,var,anv,h):
    return f'<a class="card mk" href="#m-{sl}"><div class="ctop"><span class="cic">{ic("tmpl")}</span>{stlbl[st]}</div><h3>{n}</h3><p>{d}</p><div class="cfoot"><strong>{len(var)} varianter</strong>{ic("arrow","arr")}</div></a>'
for _imp,_prs in PROJEKT.items():
    for _pr in _prs:
        _k="p-"+slug(_pr); _ms=[m for m in MT if _pr in m[5] or any(_imp_name in a for a in m[5] for _imp_name in [dict((i[0],i[1]) for i in IMPRINTS)[_imp]]) or "Alla projekt och imprints" in m[5] or "Alla imprints" in m[5]]
        _lst="<ul>"+"".join(f'<li><a class="plink" href="#m-{m[0]}">{m[1]}</a></li>' for m in _ms)+"</ul>"
        sections[_k]=sections[_k].replace('<h3>Mallar</h3><p>Projektets egna versioner av Sjöhäxans mallar.</p><p class="tomt">Tomt än</p>','<h3>Mallar</h3><p>Projektets egna versioner av Sjöhäxans mallar.</p>'+_lst)
sections["mallar"] = f'''<h1>Mallar</h1><p class="lead">Varje mall är ett litet projekt. Välj en mall för att se varianter, storlekar och var den används.</p><div class="cards">{"".join(mallkort(*m) for m in MT)}</div>'''
for sl,n,st,d,var,anv,h in MT:
    sections["m-"+sl]=f'''<p class="order"><a href="#mallar" class="crumb">MALLAR</a> · MALL</p><h1>{n} {stlbl[st]}</h1><p class="lead">{d}</p>
<div class="impgrps"><div class="impgrp"><h3>Varianter</h3><ul>{"".join(f"<li>{v}</li>" for v in var)}</ul></div><div class="impgrp"><h3>Används i</h3><ul>{"".join((f'<li><a class="plink" href="#p-{slug(x)}">{x}</a></li>' if x in sum(PROJEKT.values(),[]) else f"<li>{x}</li>") for x in anv)}</ul></div><div class="impgrp"><h3>Delar</h3><p>Ryggraden är gemensam: grid, typografi och avsändare. Accentfärg, mönster och storlek varierar per projekt.</p></div></div>
{h if h else '<p class="tomt" style="margin-top:40px">Inte påbörjad</p>'}'''
sections["filmer"] = f'''<h1>Filmer</h1><p class="lead">PR-filmen, 64 sekunder i sju scener.</p>{iframe("PrFilm",640)}<div class="text">{md("PR-filmen.md")}</div>'''
sections["feedback"] = '''<h1>Feedback</h1><p class="lead">Kommentera och godkänn: Utkast, Granskas, Godkänd, Avvisad.</p>
<div class="info"><strong>Inte kopplat än.</strong> Tills vidare skriver du dina kommentarer i projektet, så uppdaterar Claude sidan.</div>
<table class="mini"><tr><th>Del</th><th>Status</th></tr><tr><td>Bläckfisken (märke)</td><td>Utkast</td></tr><tr><td>Färger och typografi</td><td>Utkast</td></tr><tr><td>Åtta ikoner</td><td>Utkast</td></tr><tr><td>Antagningskortet</td><td>Utkast</td></tr><tr><td>PR-filmen</td><td>Utkast</td></tr><tr><td>Sjöhäxan (karaktär)</td><td>Skissas</td></tr></table>'''
files = [("Loggor",[(f"assets/Logos/{n}.svg",n) for n in logos]),("Ikoner",[(f"assets/Ikoner/{n}-{v}.svg",f"{n}-{v}") for n in icons for v in ("glaciar","djupvatten")]),("Layoutgrid",[(f"mallar/layout/{f['id']}.svg",f["namn"]+".svg") for f in json.load(open(os.path.join(root,"mallar/layout/layout.json"),encoding="utf-8"))]),("Mallar",[("mallar/sjohaxan-scorecard.docx","Scorecard (svenska).docx"),("mallar/sjohaxan-scorecard-en.docx","Scorecard (English).docx")]),("Sjöhäxan, utkast",[("assets/Sjohaxan/logga-utkast-djupvatten.png","logga-utkast-djupvatten.png"),("assets/Sjohaxan/logga-utkast-glaciar.png","logga-utkast-glaciar.png"),("assets/Sjohaxan/flatan.png","flatan.png")]),("Kod",[("tokens.css","tokens.css"),("tokens.json","tokens.json")])]
sections["nedladdningar"] = '<h1>Nedladdningar</h1><p class="lead">Allt är utkast tills det märks Godkänd.</p>'+"".join(f'<h2>{g}</h2><ul class="files">'+"".join(f'<li><a href="{p}" download>{ic("down","ic sm")}{n}</a></li>' for p,n in fs)+'</ul>' for g,fs in files)

navhtml = "".join(f'<a href="#{id}" data-s="{id}">{ic(k)}<span>{t}</span>{"<i></i>" if s=="pagar" else ""}</a>' for id,k,t,s in nav)
navhtml = navhtml.replace('<span>Mallar</span><i></i></a>','<span>Mallar</span><i></i></a>'+"".join(f'<a class="sub" href="#m-{m[0]}" data-s="m-{m[0]}"><span>{m[1]}</span></a>' for m in MT),1)
navhtml += '<p class="navrub">IMPRINTS</p>' + "".join(f'<a href="#{i[0]}" data-s="{i[0]}"><span class="dot" style="background:{i[2]}"></span><span>{i[1]}</span></a>'+"".join(f'<a class="sub" href="#p-{slug(pr)}" data-s="p-{slug(pr)}"><span>{pr}</span></a>' for pr in PROJEKT.get(i[0],[])) for i in IMPRINTS)
navhtml = navhtml.replace('</a><a href="#guide"','</a><p class="navrub">SEKTIONER</p><a href="#guide"',1)
body = "".join(f'<section id="s-{k}" hidden>{v}</section>' for k,v in sections.items())

page = f'''<!doctype html><html lang="sv"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Sjöhäxan Förlagsbyrå · Brand studio</title><link rel="icon" href="assets/Logos/mark-koppar.svg">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,wght@0,400;0,500;1,400&family=Karla:wght@400;600&family=IBM+Plex+Mono:wght@500&display=swap">
<link rel="stylesheet" href="tokens.css"><link rel="stylesheet" href="studio.css">
</head><body>
<aside><a class="brand" href="#dashboard"><img src="assets/Sjohaxan/logga-utkast-glaciar.png" alt=""><span><b>Sjöhäxan</b><em>Communications</em></span></a>
<nav>{navhtml}</nav>
<div class="proto"><strong>Utkast v1</strong><p>Öppen länk, dold för sökmotorer. Inloggning och roller kan läggas till senare.</p></div></aside>
<button class="meny" aria-label="Meny" onclick="document.body.classList.toggle('open')">{ic("dash")}</button>
<main>{body}</main>
<script>
function show(){{var s=(location.hash||'#dashboard').slice(1);if(!document.getElementById('s-'+s))s='dashboard';
document.querySelectorAll('main section').forEach(function(e){{e.hidden=e.id!=='s-'+s}});
document.querySelectorAll('nav a').forEach(function(a){{a.classList.toggle('on',a.dataset.s===s)}});
document.body.classList.remove('open');window.scrollTo(0,0)}}
addEventListener('hashchange',show);show();
</script></body></html>'''
open(os.path.join(root,"index.html"),"w",encoding="utf-8").write(page)
