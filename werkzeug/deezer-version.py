#!/usr/bin/env python3
"""Baut aus index.html die Vorzeige-Version nur mit Deezer (eigenes Repo).
Aufruf: python3 werkzeug/deezer-version.py <Zielordner> <Repo-Name>"""
import re,sys,os,shutil
H=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));Z,N=sys.argv[1],sys.argv[2]
s=open(H+'/index.html').read()
def R(a,b,n=1):
    global s
    if s.count(a)!=n: raise SystemExit('Stelle nicht gefunden (%d): %s'%(s.count(a),a[:110]))
    s=s.replace(a,b)
def X(p,b,n=1):
    global s
    s,k=re.subn(p,lambda m:b,s,flags=re.S|re.M)
    if k!=n: raise SystemExit('Muster (%d): %s'%(k,p[:110]))
def cut(a,b,new=''):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
# Verbindung und Steuerung raus
X(r"^const IDS=\{.*?\};?$","")
X(r"^const sp=s=>.*?$","const dzUrl=s=>{const id=DZ[sk(s)]||DZID[sk(s)];return id?'https://www.deezer.com/track/'+id:'https://www.deezer.com/search/'+encodeURIComponent(s[0]+' '+s[1])};")
cut("/* ---------- Spotify ---------- */","function setMsg(","""/* ---------- Speicher und Wiedergabe ---------- */
const RURI='https://lukasdrsl.github.io/LuxisMusicQuiz/';
const ls={g:k=>{try{return localStorage.getItem('dzv_'+k)}catch(e){return null}},s:(k,v)=>{try{v==null?localStorage.removeItem('dzv_'+k):localStorage.setItem('dzv_'+k,v)}catch(e){}}};
let PL=null;
""")
cut("/* Läuft unsichtbar im Hintergrund:","async function playCur(","""/* Hörproben sind 30 Sekunden lang, länger darf das Zeitlimit deshalb nicht sein */
const tmNo=t=>!t||t>30;
function tmFix(){if(MP.savedTimer===null&&tmNo(cfg.timer))cfg.timer=30}
function tmSet(v){return !tmNo(v)}
const tmNote=()=>'';
""")
R("if(!spUse()){pvPlay(s,rv);return}\nreturn spGo(s,rv)}","pvPlay(s,rv)}")
cut("async function spGo(","async function pz(")
R("try{PV.pause()}catch(e){}if(!SP.on||!SP.run){if(!silent)setMsg('Pausiert');return}\nreturn spStop(silent)}","try{PV.pause()}catch(e){}if(!silent)setMsg('Pausiert')}")
cut("async function spStop(","/* ---------- Hörprobe ohne Spotify")
R("/* ---------- Hörprobe ohne Spotify (Deezer, 30 Sek.)","/* ---------- Hörprobe (Deezer, 30 Sek.)")
R("if(SP.on&&SP.run){SP.run=false;spStop(true)}","")
R("if(!u&&SP.on)return spGo(s,rv);/* keine Hörprobe: dann eben Spotify */\n","")
R('<a href="${sp(s)}" target="_blank" rel="noopener">In Spotify öffnen</a>','<a href="${dzUrl(s)}" target="_blank" rel="noopener">In Deezer öffnen</a>')
R("if(SP.on&&e.name!='NotAllowedError')return spGo(s,rv);","")
cut("function spStatus(){","async function boot(){","function upd(){}\n")
cut("if(u.get('code')){try{","const tc=(u.get('tv')")
R("/* ---------- Ende Spotify ---------- */","/* ---------- Ende Wiedergabe ---------- */")
s=s.replace("||SP.name||'')","||'')")
R("else if(SP.on&&SP.player&&SP.wasDev&&(!SP.dev||Date.now()-(SP.hidAt||0)>20000))spReconnect();","")
R("if(document.hidden)SP.hidAt=Date.now();","")
R("""${SP.on?' Dein Spotify ist verbunden, die Songs starten automatisch.':' <span class="mut">Du bist nicht mit Spotify verbunden, deshalb hörst du 30-Sekunden-Hörproben direkt in der App.</span>'}"""," Die 30-Sekunden-Hörproben laufen direkt in der App.")
R("const snd=s=>SP.on||","const snd=s=>")
X(r'^<div class="hm-sp" role="button".*?</div>$','<div class="hm-sp"><span class="dot ok"></span>30-Sekunden-Hörproben von Deezer · nur für den privaten Gebrauch</div>')
X(r"^\$\{SP\.on\?`<button class=\"ghost\" id=\"fsb\".*?$","`")
X(r"^async function fsSpotify\(\)\{.*?^finally\{b\.disabled=false\}\}$","")
R("if(TRUN&&!spUse())","if(TRUN)");R("${spUse()?'Song abspielen':'Hörprobe abspielen'}","Hörprobe abspielen");R("(spUse()?'Song abspielen':'Hörprobe abspielen')","'Hörprobe abspielen'",2)
R(" Wer Spotify verbunden hat, hört den ganzen Song, alle anderen eine 30-Sekunden-Hörprobe.","")
R("/* immer die Hörprobe, auch mit Spotify: Spotify startet und stoppt zu träge für 0,1 s */\n","")
# Einstellungen
X(r'^<div class="s2-spc">.*?^\$\{sw\(\'mid\'.*?$','<p class="mut" style="margin:12px 16px">Alle Songs laufen als 30-Sekunden-Hörproben von <a href="https://www.deezer.com" target="_blank" rel="noopener">Deezer</a>. Die Musik ist nur für den privaten Gebrauch in der Familie gedacht.</p>')
R("if(!keep&&SP.on&&!DEVLOAD)setTimeout(devLoad,0);","")
cut("/* ---------- Geräteauswahl (Spotify Connect) ---------- */","const airOK=","/* ---------- Wiedergabe auf ---------- */\n")
cut("async function devLoad(){","const devChipIn=","""const devBlock=()=>`<div class="dv-h"><span>🔊 Wiedergabe auf</span></div><div class="dv-l"><button class="dv-r sel" aria-pressed="true"><span class="dv-i">📱</span><span class="dv-t"><b>Dieses Gerät<span class="dv-b">aktiv</span></b><small>Hörproben direkt in Hit-Duell</small></span><span class="dv-c">✓</span></button>${airOK()?`<button class="dv-r" onclick="airPick()"><span class="dv-i">📡</span><span class="dv-t"><b>AirPlay-Lautsprecher wählen</b><small>z. B. HomePod oder Apple TV</small></span><span class="s2-chev">›</span></button>`:''}</div><p class="dv-hint">Für eine Box: das Handy per Bluetooth koppeln${airOK()?' oder AirPlay nutzen':''}, dann kommt der Ton automatisch dort raus.</p>`;
""")
R("`${DIC[devType()]||'📱'} ${esc(devName())}<svg","`📱 Dieses Gerät<svg")
R("if(SP.on)devLoad()}","}")
# Einsatz! braucht ganze Songs
X(r"^\{id:'cue',l1:.*?$","");cut("/* ---------- Einsatz! (Gesangseinsatz","/* ---------- Underground, id tipp")
R("if(cfg.mode=='cue')return cuStart();","")
# Zeitlimit
X(r"\bTL=\[(?=[^\]]*45)[^\]]*\]","TL=[15,30]")
# keine Bestenliste: dort stehen echte Namen aus der Familie
R("${o.can?`<div class=\"card\" id=\"sub\">","${false?`<div class=\"card\" id=\"sub\">")
X(r"\$\{false\?`<div class=\"card\" id=\"sub\">.*?</div></div>`:''\}\n","")
R('<h2>${o.lbt}</h2><div class="card" id="lb"></div>','')
R(";lbShow(document.getElementById('lb'),o.lbm,o.lbd,o.lbl)}","}")
cut("async function lbGet(","let LAST=null;");cut("async function submitScore(){","/* ---------- Ende Bestenliste ---------- */")
R('<button onclick="board()">🏆 Bestenliste</button>','')
R("${row('🏆','#f4a300','Bestenliste','Online-Rekorde aller Spieler','board()')}","")
R("Gilt auch für Bestenliste und Multiplayer","Gilt auch für Multiplayer")
R("n.textContent='Morgen gibt es fünf neue Rätsel.';l.after(n)}","n.textContent='Morgen gibt es fünf neue Rätsel.';document.querySelector('.g2-end').append(n)}")
R("const can=day&&sbOn();","const can=false;")
R("/* ---------- Online-Bestenliste (Supabase) ---------- */","/* ---------- Mehrspieler-Dienst (Supabase) ---------- */")
# Songs verlinken auf Deezer
R("${gCover(r[0])}<b>${esc(r[0][1])}<small>","${gCover(r[0])}<b>${r[0][2]?`<a href=\"${dzUrl(r[0])}\" target=\"_blank\" rel=\"noopener\" style=\"color:inherit\">${esc(r[0][1])}</a>`:esc(r[0][1])}<small>")
# Anleitung
X(r"<li><b>Spotify verbinden:</b>.*?</li>","<li><b>Musik:</b> Alle Songs laufen als 30-Sekunden-Hörproben von Deezer direkt im Spiel, ganz ohne Anmeldung. Am Ende einer Runde führt jeder Songtitel zum ganzen Song bei Deezer.</li>")
R("Mit 15, 30 oder 45 Sekunden startet der Song automatisch mitten im Song, meist beim Refrain, und die Uhr läuft.","Mit 15 oder 30 Sekunden startet die Hörprobe automatisch und die Uhr läuft.")
R("Hier laufen immer die Hörproben von Deezer, auch wenn Spotify verbunden ist. Nur so stoppt die Musik auf die Zehntelsekunde genau. ","")
R(", speicherst sie als Spotify-Playlist","")
R(" Wer nicht mit Spotify verbunden ist, hört automatisch eine 30-Sekunden-Hörprobe.","")
R(" und haben eine eigene Bestenliste.</li>",".</li>")
X(r"^<li><b>Bestenliste:</b>.*?</li>$","")
# Sprache: beim ersten Besuch nach der Browser-Sprache, danach gilt die eigene Wahl
R("const app=document.getElementById(\"app\");","const app=document.getElementById(\"app\");\nfunction langGo(){ls.s('hd_lang','en');location.href='en/'+location.search}")
R("<title>Hit-Duell</title>","<title>Hit-Duell</title>\n<!--SPRACHE--><script>try{if((localStorage.getItem('dzv_hd_lang')||(/^de/i.test(navigator.language||'de')?'de':'en'))=='en'&&!/[?&]tv/.test(location.search))location.replace('en/'+location.search)}catch(e){}</script><!--/SPRACHE-->")
R('<button onclick="tut()">📖 Anleitung</button>','<button onclick="tut()">📖 Anleitung</button><button onclick="langGo()">🌐 English</button>')
R("${row('🔄','#6c6a86','App neu laden'","${row('🌐','#0891b2','🌐 English'.slice(3),'The whole game in English','langGo()')}${row('🔄','#6c6a86','App neu laden'")
R("Mindestens ein Gerät hat eine andere Version. Dort","Mindestens ein Gerät hat eine andere Version oder Sprache. Dort")
s=s.replace("LuxisMusicQuiz",N)
os.makedirs(Z,exist_ok=True);os.makedirs(Z+'/tv',exist_ok=True)
open(Z+'/index.html','w').write(s)
for f in ['apple-touch-icon.png','bricolage.woff','icon-192.png','icon-512.png','icon-maskable.png','manifest.json','tv/index.html']: shutil.copy(H+'/'+f,Z+'/'+f)
s=open(H+'/datenschutz.html').read()
X(r"<section><h2>Bestenliste</h2>.*?</section>\n\n","");X(r"<section><h2>Songtexte: LRCLIB</h2>.*?</section>\n\n","")
R("Musik: Deezer und Spotify","Musik: Deezer");X(r"\n<p><b>Spotify \(freiwillig\):</b>.*?</p></section>","</section>")
R("Die Programmbibliothek für die Bestenliste","Die Programmbibliothek für die Mehrspieler-Räume")
R("an die anderen Geräte im Raum geschickt.","(Supabase Inc., USA) an die anderen Geräte im Raum geschickt. Bei Anbietern mit Sitz in den USA kann eine Übermittlung in die USA nicht ausgeschlossen werden.")
open(Z+'/datenschutz.html','w').write(s)
open(Z+'/README.md','w').write(f"""# Hit-Duell

A free, non-commercial music quiz for family and friends, built by a hobby developer in Germany.

**Try it:** [English](https://lukasdrsl.github.io/{N}/en/) · [Deutsch](https://lukasdrsl.github.io/{N}/)

- 30-second previews, cover art, search and popularity rank come from the public Deezer API
- Previews are streamed from Deezer, no audio files are stored or offered for download
- Song titles in the round results link to the full track on Deezer
- No ads, no purchases, no account, no tracking
- Available in English and German

Contact: lukas_dresel@outlook.de

© 2026 Lukas Dresel. All rights reserved. The source code is public so the website can be hosted here; it is not licensed for reuse.
""")
for f in ['index.html','datenschutz.html','README.md','tv/index.html']:
    t=open(Z+'/'+f).read()
    if re.search('spotify|sp_at|LuxisMusicQuiz',t,re.I): print('ACHTUNG, Rest in',f,[t[max(0,m.start()-60):m.end()+30] for m in re.finditer('spotify|sp_at|LuxisMusicQuiz',t,re.I)][:12])
import subprocess
subprocess.run(['node',H+'/werkzeug/englisch.js',Z],check=True)
print('fertig',Z)
