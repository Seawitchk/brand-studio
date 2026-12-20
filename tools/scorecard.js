const fs=require('fs');
const {Document,Packer,Paragraph,TextRun,ImageRun,Table,TableRow,TableCell,WidthType,ShadingType,BorderStyle,AlignmentType,Header,Footer,PageNumber,HeadingLevel,LevelFormat,HorizontalPositionRelativeFrom,VerticalPositionRelativeFrom,TextWrappingType,HeightRule,VerticalAlign}=require('docx');
const [,,lang,out]=process.argv;
const D='17313E',COP='B24B2B',MUTE='4A6A7C',SAL='56684F',LIN='F4F0E6',LINE='C9D6DB';
const T={
sv:{kicker:'KREATIVT EKOSYSTEM',title:'Scorecard',sub:'Verkets själ, på en sida i taget. Fyll i med handen eller på skärmen.',
fields:[['Projekt',''],['Imprint','Förlagsbyrån · Mystical Travels · Healing'],['Datum',''],['Version','']],
foot:'Sjöhäxan Communications · Scorecard',page:'Sida ',
s:[['Idealläsaren',['Vem skulle beröras av det här?','Vem skulle tyst viska ”tack” efter att ha läst det?','Vilken del av mig talar jag till? (Till exempel mitt yngre jag, min dotter, en anmoder eller mitt framtida jag.)']],
['Ton',['Vilken känslomässig atmosfär bär jag?','Exempel: ”Tyst motstånd”, ”Sensuell utgrävning”, ”Mytisk realism”, ”Hemsökt och sant”.','Det här är din förankring i verkets kärna.']],
['Grafisk profil',['Typsnitt, färger, symboler och texturer som speglar verkets själ.','Arketypiska element (till exempel benvit text eller ormmönster).','Ett visuellt ankare, inte marknadsföring. Välj accentfärg ur Blue Flame.']],
['Kreativ konstellation',['Vilka verk, författare och konstnärer känns som kreativa syskon?','Vilken släktlinje är jag en del av?','Det handlar om släktskap, inte konkurrens.']],
['Mötesplatser',['Hur vill verket möta sina läsare?','Möjligheter: salonger, promenader, meditationer, ljud, privata brev, delning i små grupper.','Låt mötet vara intimt och valt.']],
['Spridning',['Var och hur ska verket leva?','Ett privat altarexemplar? En hylla på det lokala kaféet? En tyst release på nätet?','Du väljer balansen mellan det heliga och det offentliga.']],
['Kreativ näring',['Vad behöver jag för att fortsätta skapa?','Hur kan pengar, stöd eller ömsesidighet flöda in naturligt?','Vilket energiutbyte känns rätt?']]]},
en:{kicker:'CREATIVE ECOSYSTEM',title:'Scorecard',sub:'The soul of the work, one page at a time. Fill in by hand or on screen.',
fields:[['Project',''],['Imprint','Förlagsbyrån · Mystical Travels · Healing'],['Date',''],['Version','']],
foot:'Sjöhäxan Communications · Scorecard',page:'Page ',
s:[['Ideal Reader',["Who would be moved by this?","Who would whisper ‘thank you’ silently after reading it?","What part of me am I speaking to? (e.g. a younger self, my daughter, an ancestor, my future self)"]],
['Tone',["What emotional atmosphere am I holding?","Examples: ‘Quiet resistance’, ‘Sensual excavation’, ‘Mythical realism’, ‘Haunting & true’.","This is your tether to the work’s essence."]],
['Graphic Profile',["Fonts, colors, symbols, textures that reflect the soul of the work.","Archetypal elements (e.g. bone-white font, snake patterns).","Use as a visual anchor, not marketing. Pick an accent from Blue Flame."]],
['Creative Constellation',["What works, authors and artists feel like creative siblings?","Which lineage am I a part of?","This is about kinship, not competition."]],
['Connection Channels',["How does this work want to connect?","Options: salons, walks, meditations, audio, private letters, small group shares.","Let connection be intimate and chosen."]],
['Distribution',["Where and how will this live?","Private altar copy? Local café shelf? Silent online release?","You choose the sacred/public balance."]],
['Creative Nourishment',["What do I need to keep creating?","How might money, support, or reciprocity flow in naturally?","What energetic exchange feels right?"]]]}}[lang];
const HF='Bodoni Moda',BF='Karla';
const none={style:BorderStyle.NONE,size:0,color:'FFFFFF'};
const W=9026-2*0; // A4 text width with margins below
const textW=11906-1700-1300;
const logo=fs.readFileSync('/tmp/sc/logo-djupvatten.png'); const braid=fs.readFileSync('/tmp/sc/flata.png');
const braidImg=()=>new Paragraph({children:[new ImageRun({type:'png',data:braid,transformation:{width:30,height:800},
  floating:{horizontalPosition:{relative:HorizontalPositionRelativeFrom.PAGE,offset:Math.round(0.42*914400)},verticalPosition:{relative:VerticalPositionRelativeFrom.PAGE,offset:Math.round(0.55*914400)},wrap:{type:TextWrappingType.NONE},behindDocument:true,allowOverlap:true},altText:{name:'Flätan',description:'Sjöhäxans röda fläta',title:'Flätan'}})]});
const p=(t,o={})=>new Paragraph({...o,children:[new TextRun({text:t,...(o.run||{})})]});
const children=[];
children.push(new Paragraph({alignment:AlignmentType.LEFT,spacing:{after:240},children:[new ImageRun({type:'png',data:logo,transformation:{width:110,height:125},altText:{name:'Sjöhäxan',description:'Sjöhäxan Communications logotyp',title:'Sjöhäxan'}})]}));
children.push(p(T.kicker,{spacing:{after:60},run:{font:BF,size:18,bold:true,color:COP,characterSpacing:60}}));
children.push(new Paragraph({heading:HeadingLevel.TITLE,children:[new TextRun(T.title)]}));
children.push(p(T.sub,{spacing:{after:300},run:{font:BF,size:22,italics:true,color:MUTE}}));
const lw=2000;
children.push(new Table({width:{size:textW,type:WidthType.DXA},columnWidths:[lw,textW-lw],borders:{top:none,bottom:none,left:none,right:none,insideHorizontal:none,insideVertical:none},
 rows:T.fields.map(([k,v])=>new TableRow({height:{value:520,rule:HeightRule.ATLEAST},children:[
  new TableCell({width:{size:lw,type:WidthType.DXA},verticalAlign:VerticalAlign.BOTTOM,borders:{top:none,left:none,right:none,bottom:{style:BorderStyle.SINGLE,size:4,color:LINE}},children:[p(k.toUpperCase(),{run:{font:BF,size:16,bold:true,color:SAL,characterSpacing:40}})]}),
  new TableCell({width:{size:textW-lw,type:WidthType.DXA},verticalAlign:VerticalAlign.BOTTOM,borders:{top:none,left:none,right:none,bottom:{style:BorderStyle.SINGLE,size:4,color:LINE}},children:[p(v,{run:{font:BF,size:20,color:MUTE}})]})]}))}));
T.s.forEach(([h,qs],i)=>{
  children.push(new Paragraph({heading:HeadingLevel.HEADING_1,pageBreakBefore:i%2===1,children:[new TextRun({text:String(i+1).padStart(2,'0')+'  ',color:COP}),new TextRun(h)]}));
  qs.forEach(q=>children.push(new Paragraph({numbering:{reference:'stj',level:0},spacing:{after:60},children:[new TextRun({text:q,font:BF,size:21,color:MUTE})]})));
  children.push(new Table({width:{size:textW,type:WidthType.DXA},columnWidths:[textW],rows:[new TableRow({cantSplit:true,height:{value:3200,rule:HeightRule.ATLEAST},children:[new TableCell({width:{size:textW,type:WidthType.DXA},shading:{type:ShadingType.CLEAR,fill:LIN,color:'auto'},margins:{top:160,bottom:160,left:220,right:220},
    borders:{top:none,right:none,bottom:none,left:{style:BorderStyle.SINGLE,size:18,color:COP}},children:[new Paragraph({children:[new TextRun({text:'',font:BF,size:22})]})]})]})]}));
});
const doc=new Document({creator:'Sjöhäxan Communications',title:'Scorecard',
 styles:{default:{document:{run:{font:BF,size:22,color:D}}},
  paragraphStyles:[
   {id:'Title',name:'Title',basedOn:'Normal',next:'Normal',run:{font:HF,size:72,color:D},paragraph:{spacing:{before:0,after:120}}},
   {id:'Heading1',name:'Heading 1',basedOn:'Normal',next:'Normal',quickFormat:true,run:{font:HF,size:36,color:D},paragraph:{spacing:{before:480,after:160},keepNext:true,outlineLevel:0,border:{bottom:{style:BorderStyle.SINGLE,size:4,color:LINE,space:6}}}},
  ]},
 numbering:{config:[{reference:'stj',levels:[{level:0,format:LevelFormat.BULLET,text:'✦',alignment:AlignmentType.LEFT,style:{run:{color:COP,font:'Segoe UI Symbol'},paragraph:{indent:{left:360,hanging:300}}}}]}]},
 sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1300,bottom:1200,left:1700,right:1300,header:600,footer:600}}},
  headers:{default:new Header({children:[braidImg(),p('SJÖHÄXAN COMMUNICATIONS',{alignment:AlignmentType.RIGHT,run:{font:BF,size:14,bold:true,color:SAL,characterSpacing:60}})]})},
  footers:{default:new Footer({children:[new Paragraph({alignment:AlignmentType.RIGHT,children:[new TextRun({text:T.foot+'   ·   '+T.page,font:BF,size:16,color:MUTE}),new TextRun({children:[PageNumber.CURRENT],font:BF,size:16,color:MUTE})]})]})},
  children}]});
Packer.toBuffer(doc).then(b=>fs.writeFileSync(out,b));
