/* Zieht alle sichtbaren deutschen Texte mit Position aus der App (für die englische Fassung) */
const LOW=new Set(["von", "noch", "deine", "und", "bis", "lagen", "lag", "haben", "hat", "nach", "richtig", "richtig!", "oder", "vor", "gesamt", "aktiv", "falsch.", "daneben", "singt?", "recht?", "einmal", "weg", "darunter", "erschien"]);const ac=require(process.env.ACORN||'/opt/node-tools/node_modules/acorn'),fs=require('fs');
module.exports=function(h){const m=[...h.matchAll(/<script>([\s\S]*?)<\/script>/g)].sort((a,b)=>b[1].length-a[1].length)[0],src=m[1],off=m.index+8;const ast=ac.parse(src,{ecmaVersion:2023});
const skip=new Set(['S','DZID','DZAL','DZQ','ART','INT','DE','WD','CV','SLV','G','HX']);const nodes=[];let quiz=0;
(function w(n,p,q){if(!n||typeof n.type!='string')return;if(n.type=='VariableDeclarator'&&skip.has(n.id.name))return;
if(n.type=='VariableDeclarator'&&/^QZ/.test(n.id.name||''))q=1;
if(n.type=='Literal'&&typeof n.value=='string')nodes.push([n.start+1,n.end-1,q,(p.type=='BinaryExpression'&&/^[!=]==?$/.test(p.operator))||p.type=='SwitchCase'||(p.type=='Property'&&p.key==n)||(p.type=='CallExpression'&&/includes|indexOf/.test(src.slice(p.callee.start,p.callee.end))),src[n.start]]);if(n.type=='TemplateElement')nodes.push([n.start,n.end,q,0,'`']);
for(const k in n){const v=n[k];if(Array.isArray(v))v.forEach(x=>x&&w(x,n,q));else if(v&&typeof v=='object'&&v.type)w(v,n,q)}})(ast,{},0);
const names=new Set();{const x=src.slice(src.indexOf('const S='),src.indexOf('const S=')+400000);for(const r of x.matchAll(/\["((?:[^"\\]|\\.)*)","((?:[^"\\]|\\.)*)",\d{4}/g)){names.add(r[1]);names.add(r[2]);names.add(r[1]+'|'+r[2])}}
const segs=[];const add=(a,b,q,c,d)=>{let t=src.slice(a,b);const l=t.length-t.trimStart().length;a+=l;t=t.trim();if(!t)return;b=a+t.length;if(!/[A-Za-zÄÖÜäöüß]{2}/.test(t)||names.has(t))return;
if(!q&&((!LOW.has(t)&&/^[a-z0-9_.#:;,()\-\/%$'\[\]+*?&=!|]*$/.test(t))||/^(#|rgba|https?:|M[\d.]+|--|\.[a-z]|[a-z-]+:)/.test(t)||/onclick|="|\\u|viewBox|^[A-Z_0-9]{4,}$|px |^var\(|=>|&&|==/.test(t)&&!/BINGO/.test(t)))return;segs.push({a,b,t,q:!!q,c,d})};
for(const [a,b,q,c,d] of nodes){const t=src.slice(a,b);if(!/[<>"]/.test(t)||q){add(a,b,q,c,d);continue}
let u=t.replace(/<svg[\s\S]*?(<\/svg>|$)/g,x=>'\u0001'.repeat(x.length)).replace(/<style[\s\S]*?(<\/style>|$)/g,x=>'\u0001'.repeat(x.length));
for(const m of u.matchAll(/((?:aria-label|placeholder|title|data-l|alt)=")([^"]*)/g))add(a+m.index+m[1].length,a+m.index+m[1].length+m[2].length,q,c,d);
u=u.replace(/^[^<>]*"[^<>]*>/,x=>'\u0001'.repeat(x.length)).replace(/<[^>]*(>|$)/g,x=>'\u0001'.repeat(x.length));
for(const m of u.matchAll(/[^\u0001]+/g))add(a+m.index,a+m.index+m[0].length,q,c,d)}
return {segs,src,off,nodes}};
