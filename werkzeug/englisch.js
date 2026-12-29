/* Macht aus der deutschen Vorzeige-Version die englische: node englisch.js <Ordner> */
const fs=require('fs'),path=require('path'),T=require('./texte.js'),EN=JSON.parse(fs.readFileSync(path.join(__dirname,'en.json'),'utf8'));const Z=process.argv[2];
let h=fs.readFileSync(Z+'/index.html','utf8');const {segs,src,off,nodes}=T(h);
/* Texte ersetzen, dazwischen deutsche Anführungszeichen anpassen */
const KEY=[],miss=new Map(),ed=[];for(const s of segs){const v=EN[s.t];if(s.c)KEY.push(s.t+(v&&v!=s.t?' -> '+v:''));if(s.c&&/^(Englisch|Alle|Deutsch)$/.test(s.t))continue;if(v===undefined){if(!s.q)miss.set(s.t,1);continue}ed.push([s.a,s.b,v])}
for(const [a,b] of nodes)for(let i=a;i<b;i++)if(src[i]=='„'||src[i]=='“')if(!ed.some(e=>i>=e[0]&&i<e[1]))ed.push([i,i+1,src[i]=='„'?'“':'”']);
ed.sort((x,y)=>x[0]-y[0]);let o='',p=0;for(const [a,b,v] of ed){if(a<p)continue;o+=src.slice(p,a)+v;p=b}o+=src.slice(p);h=h.slice(0,off)+o+h.slice(off+src.length);
const R=(a,b,n=1)=>{const c=h.split(a).length-1;if(c!=n)throw Error('Stelle ('+c+'): '+a.slice(0,90));h=h.split(a).join(b)};
R('<html lang="de">','<html lang="en">');
R('const lab=e=>e<2000?(e-1900)+"er":e+"er";','const lab=e=>e<2000?(e-1900)+"s":e+"s";');
h=h.replace(/(lab\([^()]*(?:\[[^\]]*\]|\([^)]*\))*[^()]*\)+)\+'n'/g,'$1');
R("replace('.',',')","replace('.','.')",3);
h=h.replace(/cfg\.diff\[0\]\.toUpperCase\(\)\+cfg\.diff\.slice\(1\)/g,"({leicht:'Easy',mittel:'Medium',schwer:'Hard'})[cfg.diff]");
R("l1:'Second',l2:'Second'","l1:'Split',l2:'Second'",h.includes("l1:'Second',l2:'Second'")?1:0);h=h.replace("l1:'seconds',l2:'Second'","l1:'Split',l2:'Second'").replace("l1:'Zeit',l2:'Race'","l1:'Timeline',l2:'Race'");
R("['Alle','Alle'],['Deutsch','Deutsch']","['Alle','All'],['Deutsch','German']");
R('<b>Zu spät</b>','<b>Too late</b>');
h=h.replace(/'BELIEBT'/g,"'POPULAR'").replace(/'ZUFALL'/g,"'RANDOM'").replace(/'Fehlerfrei'/g,"'Flawless'").replace(/'(\d0)er'/g,"'$1s'");
R(" drankommen?","?");R("['all','Alle','']","['all','All','']");R("d=>d[0].toUpperCase()+d.slice(1)","d=>({leicht:'Easy',mittel:'Medium',schwer:'Hard'})[d]");
R(":esc(cfg.lang)}",":(cfg.lang=='Deutsch'?'German songs':'International')}");
/* Fehlendes Wort: auf Englisch nur internationale Titel */
R("a=[0,1,2].map(k=>at(INT,77,n*3+k)),b=[0,1].map(k=>at(DE,99,n*2+k)),o=[a[0],b[0],a[1],b[1],a[2]]","a=[0,1,2,3,4].map(k=>at(INT,77,n*5+k)),o=a");
R("cfg.lang=='Deutsch'?DE:cfg.lang=='Englisch'?INT:null","INT");
/* Underground-Fragen */
const W=[['einer Farbe','a colour'],['einer Zahl','a number'],['Sonne, Regen oder anderem Wetter','sun, rain or other weather'],['einem Tier','an animal'],['einem Körperteil','a body part'],['Nacht oder night','night'],['Liebe oder love','love'],['einem Wochentag oder Monat','a weekday or month'],['einer Stadt oder einem Land','a city or country'],['Geld','money'],['einem Getränk','a drink'],['etwas zu essen','something to eat'],['einem Fahrzeug','a vehicle'],['Sonne, Mond oder Sternen','sun, moon or stars'],['Wasser oder Meer','water or the sea'],['Feuer oder fire','fire'],['einer Jahreszeit','a season'],['einer Tageszeit','a time of day'],['einem Familienmitglied','a family member'],['König, Königin oder king, queen','king, queen or royals'],['Tanzen oder dance','dance'],['Musik, Lied oder song','music or song'],['Träumen oder dream','dream'],['Baby','baby'],['Mädchen, Frau oder girl','girl or woman'],['Mann, Junge oder boy','boy or man'],['Welt oder world','world'],['Leben oder life','life'],['Tod, Teufel oder Engel','death, devils or angels'],['Weinen, Tränen oder cry','tears or cry'],['Zuhause, Haus oder home','home or house'],['Straße, Weg oder road','a road or street'],['einem Kleidungsstück','a piece of clothing'],['einem Beruf','a job'],['Telefon oder Anrufen','a phone or calling'],['Party oder Feiern','a party'],['nein, nicht, no oder never','no, not or never'],['einem Fragewort','a question word'],['einem Gefühl','a feeling'],['rennen, gehen oder run','run or walk'],['einer Pflanze oder Blume','a plant or flower'],['Zeit, Uhr oder time','time'],['Weihnachten oder christmas','Christmas'],['einem Wort','one word'],['fünf Wörtern','five words'],['zwei gleichen Wörtern','a repeated word']];
let i0=h.indexOf('const WD=['),i1=h.indexOf('const NX=',i0),w=h.slice(i0,i1);for(const [a,b] of W){const m=w.split(new RegExp('\\[([\'"])'+a+'\\1'));if(m.length!=3)throw Error('Frage: '+a);w=m[0]+'["'+b+'"'+m[2]}
w=w.replace(/dem Buchstaben (\w) am Anfang/g,'the letter $1 at the start').replace(/Nenne einen Song, dessen Titel mit (\w) beginnt/g,'Name a song whose title starts with $1').replace(/beginnt nicht mit (\w)/g,'doesn’t start with $1').replace('Nenne einen Song, dessen Titel nur aus einem Wort besteht','Name a song with a one-word title').replace('hat mehr als ein Wort','has more than one word').replace('Nenne einen Song, dessen Titel mindestens fünf Wörter hat','Name a song with at least five words in the title').replace('hat weniger als fünf Wörter','has fewer than five words').replace('Nenne einen Song, in dessen Titel ein Wort doppelt vorkommt','Name a song with the same word twice in the title').replace('hat kein doppeltes Wort','has no repeated word');h=h.slice(0,i0)+w+h.slice(i1);
/* Adressen, Dateien, Sprache */
h=h.replace(/(const RURI='[^']*)'/,"$1en/'");h=h.replace(/APPV='([\d.]+)'/,"APPV='$1 EN'");
h=h.replace(/bricolage\.woff/g,'../bricolage.woff').replace(/((?:href=|')"?)((?:icon-\d+|apple-touch-icon)\.png)/g,'$1../$2');
h=h.replace("ls.g('dzv')","").replace(/<!--SPRACHE-->[\s\S]*?<!--\/SPRACHE-->/,'');
R("location.href='en/'+location.search","location.href='../'+location.search");R("ls.s('hd_lang','en')","ls.s('hd_lang','de')");R("🌐 English","🌐 Deutsch",2);R("The whole game in English","Das ganze Spiel auf Deutsch");
R('Hit-Duell/tv','Hit-Duell/en/tv');
fs.mkdirSync(Z+'/en/tv',{recursive:true});fs.writeFileSync(Z+'/en/index.html',h);
fs.writeFileSync(Z+'/en/manifest.json',fs.readFileSync(Z+'/manifest.json','utf8').replace(/"src": "/g,'"src": "../').replace('"lang": "de"','"lang": "en"').replace('Das Musikquiz für Zuhause','The music quiz for your living room'));
fs.writeFileSync(Z+'/en/tv/index.html',fs.readFileSync(Z+'/tv/index.html','utf8').replace('lang="de"','lang="en"').replace('Hit-Duell Fernseher','Hit-Duell TV').replace('Hit-Duell am Fernseher starten','Start Hit-Duell on your TV'));
fs.copyFileSync(__dirname+'/privacy-en.html',Z+'/en/datenschutz.html');
console.log('Vergleiche:',KEY.filter(x=>x.includes('->')).join(' | '));console.log('ohne Übersetzung:',[...miss.keys()].filter(x=>!/^(Pop|Rock|Techno|Schlager|R&B\/Soul|Disco\/Funk|Metal|Latin|Country|Tekk|Hip-Hop|Dance|Alle|Deutsch|International)$/.test(x)).join(' | '));
const W2=/\b(der|die|das|und|nicht|ein|eine|einen|ist|wird|mit|für|auf|den|dem|Punkte|Karte|Spiel|Frage|Jahr|Lied|richtig|falsch|heute)\b|[äöüß]/;const N=T(h),rest=N.nodes.map(([a,b])=>N.src.slice(a,b)).filter(t=>t.length<4000&&W2.test(t.replace(/<svg[\s\S]*?<\/svg>/g,'')));fs.writeFileSync('/tmp/rest.txt',rest.join('\n@@\n'));console.log('Verdächtig:',rest.length);
