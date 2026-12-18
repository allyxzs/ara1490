"""Trilingual page for ARA 1490 (EN default, PT, ES) — glossary card deck."""
PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>ARA 1490 — Astronomy Glossary</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 520px at 85% -10%,#78350f,transparent),radial-gradient(760px 520px at -10% 110%,#312e81,transparent),#140f04;color:#fffbeb}
.wrap{max-width:1160px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
.pill{display:inline-flex;flex-wrap:wrap;gap:6px;background:rgba(255,255,255,.07);border:1px solid rgba(253,230,138,.25);border-radius:999px;padding:6px;backdrop-filter:blur(12px)}
.pill button{border:0;border-radius:999px;padding:8px 16px;background:transparent;color:#fde68a;font-weight:700;cursor:pointer}
.pill button.on{background:linear-gradient(90deg,#fde68a,#f59e0b);color:#451a03}
h1{font-size:clamp(30px,5vw,52px);margin:18px 0 4px}.sub{color:#e7d8ae;max-width:740px;line-height:1.55}
.card{background:rgba(255,255,255,.06);border:1px solid rgba(253,230,138,.22);border-radius:26px;padding:22px;backdrop-filter:blur(14px)}
.deck{display:grid;grid-template-columns:1.35fr 1fr;gap:18px;margin-top:22px}@media(max-width:860px){.deck{grid-template-columns:1fr}}
.flip{position:relative;min-height:320px;cursor:pointer;perspective:1200px}
.inner{position:absolute;inset:0;transition:transform .6s;transform-style:preserve-3d}
.flip.flipped .inner{transform:rotateY(180deg)}
.face{position:absolute;inset:0;backface-visibility:hidden;border-radius:24px;padding:28px;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;background:linear-gradient(150deg,rgba(253,230,138,.20),rgba(245,158,11,.08));border:1px solid rgba(253,230,138,.45)}
.face.back{transform:rotateY(180deg);background:linear-gradient(150deg,rgba(49,46,129,.55),rgba(120,53,15,.35))}
.face .cat{letter-spacing:.14em;text-transform:uppercase;font-size:12px;color:#fcd34d;font-weight:800}
.face .term{font-size:clamp(34px,6vw,58px);font-weight:900;margin:12px 0;color:#fff7db}
.face .alts{color:#e7d8ae;font-size:15px}.face .def{font-size:clamp(17px,2.6vw,22px);line-height:1.6;max-width:560px}
.face .hint{margin-top:16px;color:#fcd34d;font-size:13px}
.controls{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px;align-items:center}
.btn{border:0;border-radius:999px;padding:11px 20px;font-weight:800;background:linear-gradient(90deg,#fde68a,#f59e0b);color:#451a03;cursor:pointer}
.btn.ghost{background:rgba(255,255,255,.08);color:#fde68a;border:1px solid rgba(253,230,138,.4)}
.pos{font-weight:800;color:#fde68a}
.kpis{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:12px}
.kpi{background:rgba(255,255,255,.06);border:1px solid rgba(253,230,138,.2);border-radius:20px;padding:16px}
.kpi b{font-size:30px;display:block}.kpi span{color:#e7d8ae;font-size:12px;text-transform:uppercase;letter-spacing:.08em}
input[type=search]{width:100%;border-radius:999px;border:1px solid rgba(253,230,138,.35);background:rgba(0,0,0,.35);color:#fffbeb;padding:13px 20px;font-size:16px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px;margin-top:16px}
.mini{border-radius:20px;padding:18px;background:rgba(255,255,255,.06);border:1px solid rgba(253,230,138,.18);cursor:pointer}
.mini.sel{border-color:#fde68a;box-shadow:0 0 0 2px rgba(253,230,138,.5)}
.mini h3{margin:4px 0 8px;font-size:20px}.mini p{margin:0;color:#e7d8ae;line-height:1.5;font-size:14px}
.mini .cat{letter-spacing:.12em;text-transform:uppercase;font-size:11px;color:#fcd34d;font-weight:800}
.note{color:#d6c48f;font-size:14px;line-height:1.55;margin-top:16px}
textarea{width:100%;min-height:110px;border-radius:16px;border:1px solid rgba(253,230,138,.3);background:rgba(0,0,0,.35);color:#fffbeb;padding:14px;font-family:monospace}
</style></head><body><div class="wrap">
<header><div class="pill"><strong style="padding:8px 10px">ARA 1490</strong></div>
<nav class="pill"><button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<h1 data-i18n="title"></h1><p class="sub" data-i18n="subtitle"></p>
<div class="deck">
<section class="card"><h2 data-i18n="deck"></h2>
<div class="flip" id="flip"><div class="inner">
<div class="face"><span class="cat" id="f-cat"></span><div class="term" id="f-term">–</div>
<div class="alts" id="f-alts"></div><div class="hint" data-i18n="flipHint"></div></div>
<div class="face back"><span class="cat" id="b-cat"></span><p class="def" id="b-def"></p>
<div class="hint" data-i18n="flipBack"></div></div>
</div></div>
<div class="controls"><button class="btn ghost" id="prev" data-i18n="prev"></button>
<span class="pos" id="pos"></span>
<button class="btn" id="next" data-i18n="next"></button>
<button class="btn ghost" id="shuffle" data-i18n="shuffle"></button></div></section>
<section class="card"><h2 data-i18n="indicators"></h2><div class="kpis">
<div class="kpi"><span data-i18n="terms"></span><b id="k-terms">–</b></div>
<div class="kpi"><span data-i18n="shown"></span><b id="k-shown">–</b></div>
<div class="kpi"><span data-i18n="languages"></span><b>3</b></div></div>
<h2 data-i18n="searchTitle"></h2>
<input type="search" id="q">
<div class="pill" id="cats" style="margin-top:14px"></div>
<p class="note" data-i18n="searchHint"></p></section>
</div>
<section class="card" style="margin-top:18px"><h2 data-i18n="allCards"></h2><div class="grid" id="grid"></div></section>
<section class="card" style="margin-top:18px"><h2 data-i18n="try"></h2><p class="note" data-i18n="tryHint"></p>
<textarea id="input"></textarea><br><button class="btn" id="run" data-i18n="searchBtn"></button><p id="msg" class="note"></p></section>
<p class="note" data-i18n="limits"></p></div>
<script>
const I18N={
en:{title:"Astronomy Glossary",subtitle:"A trilingual deck of astronomy terms in English, Portuguese and Spanish — flip the card, search in any language, all on your machine.",deck:"Glossary card deck",flipHint:"Click the card to reveal the definition",flipBack:"Click again to see the term",prev:"← Previous",next:"Next →",shuffle:"Shuffle deck",indicators:"Deck indicators",terms:"Terms",shown:"Shown",languages:"Languages",searchTitle:"Search the glossary",searchHint:"Search matches terms and definitions in all three languages, with or without accents.",allCards:"All cards",try:"Search via the local API",tryHint:'Paste JSON like {"query":"star","lang":"en"} and search locally.',searchBtn:"Search",limits:"Honest limits: a study glossary with concise definitions, not an official nomenclature authority. For formal terms, check the International Astronomical Union.",all:"All",stars:"Stars",planets:"Planets",galaxies:"Galaxies",observation:"Observation",motion:"Motion",level:"Level",ok:"Search updated.",err:"Invalid JSON or search.",none:"No terms match."},
pt:{title:"Glossário de Astronomia",subtitle:"Baralho trilíngue de termos de astronomia em inglês, português e espanhol — vire o cartão, busque em qualquer idioma, tudo na sua máquina.",deck:"Baralho de cartões do glossário",flipHint:"Clique no cartão para revelar a definição",flipBack:"Clique de novo para ver o termo",prev:"← Anterior",next:"Próximo →",shuffle:"Embaralhar",indicators:"Indicadores do baralho",terms:"Termos",shown:"Exibidos",languages:"Idiomas",searchTitle:"Buscar no glossário",searchHint:"A busca encontra termos e definições nos três idiomas, com ou sem acentos.",allCards:"Todos os cartões",try:"Buscar pela API local",tryHint:'Cole JSON como {"query":"estrela","lang":"pt"} e busque localmente.',searchBtn:"Buscar",limits:"Limites honestos: glossário de estudo com definições concisas, não é autoridade oficial de nomenclatura. Para termos formais, consulte a União Astronômica Internacional.",all:"Todos",stars:"Estrelas",planets:"Planetas",galaxies:"Galáxias",observation:"Observação",motion:"Movimento",level:"Nível",ok:"Busca atualizada.",err:"JSON ou busca inválidos.",none:"Nenhum termo encontrado."},
es:{title:"Glosario de Astronomía",subtitle:"Mazo trilingüe de términos de astronomía en inglés, portugués y español — gira la tarjeta, busca en cualquier idioma, todo en tu máquina.",deck:"Mazo de tarjetas del glosario",flipHint:"Haz clic en la tarjeta para revelar la definición",flipBack:"Haz clic otra vez para ver el término",prev:"← Anterior",next:"Siguiente →",shuffle:"Barajar",indicators:"Indicadores del mazo",terms:"Términos",shown:"Mostrados",languages:"Idiomas",searchTitle:"Buscar en el glosario",searchHint:"La búsqueda encuentra términos y definiciones en los tres idiomas, con o sin acentos.",allCards:"Todas las tarjetas",try:"Buscar por la API local",tryHint:'Pega JSON como {"query":"estrella","lang":"es"} y busca localmente.',searchBtn:"Buscar",limits:"Límites honestos: glosario de estudio con definiciones concisas, no es una autoridad oficial de nomenclatura. Para términos formales, consulta la Unión Astronómica Internacional.",all:"Todos",stars:"Estrellas",planets:"Planetas",galaxies:"Galaxias",observation:"Observación",motion:"Movimiento",level:"Nivel",ok:"Búsqueda actualizada.",err:"JSON o búsqueda no válidos.",none:"Ningún término coincide."}};
const CATS=["stars","planets","galaxies","observation","motion"];
let lang=localStorage.getItem("ara1490-lang")||"en"; if(!I18N[lang])lang="en";
let all=[],shown=[],idx=0,cat=null;
const fold=s=>s.toLowerCase().normalize("NFKD").replace(/[\\u0300-\\u036f]/g,"");
function esc(s){return s.replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));}
function apply(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i18n]").forEach(e=>e.textContent=I18N[lang][e.dataset.i18n]);
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 document.getElementById("cats").innerHTML='<button data-cat="" class="'+(cat?"":"on")+'">'+I18N[lang].all+'</button>'+
  CATS.map(c=>'<button data-cat="'+c+'" class="'+(cat===c?"on":"")+'">'+I18N[lang][c]+'</button>').join("");
 document.querySelectorAll("[data-cat]").forEach(b=>b.onclick=()=>{cat=b.dataset.cat||null;filter();});
 render();}
function filter(){const q=fold(document.getElementById("q").value.trim());
 shown=all.filter(t=>(!cat||t.category===cat)&&(!q||["en","pt","es"].some(l=>fold(t[l].term+" "+t[l].definition).includes(q))));
 idx=0;document.getElementById("flip").classList.remove("flipped");render();}
function render(){const t=I18N[lang];
 document.getElementById("k-terms").textContent=all.length;
 document.getElementById("k-shown").textContent=shown.length;
 const cur=shown[idx];
 document.getElementById("pos").textContent=shown.length?(idx+1)+" / "+shown.length:"0 / 0";
 if(cur){document.getElementById("f-cat").textContent=t[cur.category]+" · "+t.level+" "+cur.level;
  document.getElementById("b-cat").textContent=cur[lang].term;
  document.getElementById("f-term").textContent=cur[lang].term;
  document.getElementById("f-alts").textContent=["en","pt","es"].filter(l=>l!==lang).map(l=>l.toUpperCase()+": "+cur[l].term).join("  ·  ");
  document.getElementById("b-def").textContent=cur[lang].definition;}
 else{document.getElementById("f-term").textContent=t.none;document.getElementById("f-alts").textContent="";
  document.getElementById("b-def").textContent=t.none;document.getElementById("f-cat").textContent="";document.getElementById("b-cat").textContent="";}
 document.getElementById("grid").innerHTML=shown.map((x,i)=>'<article class="mini'+(i===idx?" sel":"")+'" data-i="'+i+'"><span class="cat">'+t[x.category]+'</span><h3>'+esc(x[lang].term)+'</h3><p>'+esc(x[lang].definition)+'</p></article>').join("");
 document.querySelectorAll("[data-i]").forEach(e=>e.onclick=()=>{idx=+e.dataset.i;document.getElementById("flip").classList.remove("flipped");render();window.scrollTo({top:0,behavior:"smooth"});});}
document.getElementById("flip").onclick=()=>document.getElementById("flip").classList.toggle("flipped");
document.getElementById("prev").onclick=()=>{if(shown.length){idx=(idx-1+shown.length)%shown.length;document.getElementById("flip").classList.remove("flipped");render();}};
document.getElementById("next").onclick=()=>{if(shown.length){idx=(idx+1)%shown.length;document.getElementById("flip").classList.remove("flipped");render();}};
document.getElementById("shuffle").onclick=()=>{for(let i=shown.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[shown[i],shown[j]]=[shown[j],shown[i]];}idx=0;document.getElementById("flip").classList.remove("flipped");render();};
document.getElementById("q").oninput=filter;
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1490-lang",lang);apply();});
document.getElementById("run").onclick=async()=>{try{const r=await fetch("/api/glossary",{method:"POST",headers:{"Content-Type":"application/json"},body:document.getElementById("input").value});
 if(!r.ok)throw 0;const d=await r.json();shown=d.terms;idx=0;render();document.getElementById("msg").textContent=I18N[lang].ok;}
 catch(e){document.getElementById("msg").textContent=I18N[lang].err;}};
fetch("/api/demo").then(r=>r.json()).then(d=>{all=d.terms;shown=all.slice();apply();});
document.getElementById("input").value=JSON.stringify({query:"star",lang:"en"},null,2);
apply();
</script></body></html>
"""
