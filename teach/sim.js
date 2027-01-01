/* 心臟 MRI 教學用的示意影像：左心室短軸切面，由心尖往心底看。全部由公式計算，不是病人影像。
   角度：0 側壁、90 前壁、180 中隔、270 下壁。r：0 心內膜、1 心外膜。 */
const SIM=(()=>{
const rng=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
const cl=(v,a,b)=>v<a?a:v>b?b:v,ss=(a,b,x)=>{x=cl((x-a)/(b-a),0,1);return x*x*(3-2*x)};
function field(seed,n=24){const r=rng(seed),g=[];for(let i=0;i<n*n;i++)g.push(r());return(x,y)=>{x=((x%n)+n)%n;y=((y%n)+n)%n;const i=x|0,j=y|0,u=x-i,v=y-j,a=(p,q)=>g[((q+n)%n)*n+(p+n)%n],f=t=>t*t*(3-2*t),U=f(u),V=f(v);return(a(i,j)*(1-U)+a(i+1,j)*U)*(1-V)+(a(i,j+1)*(1-U)+a(i+1,j+1)*U)*V}}
const W=300,H=270,CX=172,CY=142;
const arc=(t,a,b)=>{const d=((t-a)%360+360)%360;return d<=((b-a)%360+360)%360};
/* 在角度範圍內的平滑權重 */
const aw=(t,a,b,s=9)=>{const m=(a+b)/2,h=(b-a)/2;let d=Math.abs(((t-m)%360+540)%360-180);return 1-ss(h-s,h+s,d)};
const TER={lad:[62,178],rca:[182,298],lcx:[302,418]};
/* 延遲顯影分布：回傳 0–1；mvo 回傳 -1 表示中央暗區 */
function scar(o,t,r,n){const w=(a,b,c,d,s=.07)=>aw(t,a,b)*ss(c-s,c+s,r)*(1-ss(d-s,d+s,r));
 switch(o.pat){
  case"lad":case"rca":case"lcx":{const[a,b]=TER[o.pat],m=o.tm??.5,e=aw(t,a+6,b-6)*(1-ss(m-.06,m+.06,r-.12*(n-.5)));if(o.mvo&&e>.5&&m>.45&&r>.08&&r<m*.66&&aw(t,a+24,b-24,6)>.5)return-1;return e}
  case"mid":return w(122,238,.34,.64)*(.75+.4*n);
  case"epi":return w(292,380,.56,1.2)*(.8+.3*n);
  case"rvip":return Math.max(w(108,134,.25,.8),w(226,252,.25,.8))*(.55+.8*n);
  case"fabry":return w(302,352,.34,.86)*(.9+.15*n);
  case"amy":return(1-ss(.5,.95,r))*(.7+.45*n);
  case"sarc":return Math.max(w(128,205,.45,1.2),w(300,338,.5,1.2),w(66,88,.3,.75))*(.85+.3*n);
  case"ring":return ss(.58,.7,r)*(.55+.6*n);
 }return 0}
/* 幾何：回傳組織代號與 (角度, r) */
function geo(o){const wall=o.wall??21,rad=o.rad??41;return(x,y)=>{const dx=x-CX,dy=y-CY,d=Math.hypot(dx,dy),t=(Math.atan2(-dy,dx)*57.2958+360)%360,ro=rad+wall+(o.asym?aw(t,110,215,26)*o.asym:0)-(o.thin?aw(t,...TER[o.thin],14)*wall*.55:0);
 if(d<rad){const p=Math.hypot(x-(CX+rad*.56),y-(CY-rad*.5)),q=Math.hypot(x-(CX-rad*.05),y-(CY+rad*.7));if((p<7.5||q<7.5)&&!o.nopap)return{k:"m",t,r:.1,pap:1};if(o.clot&&Math.hypot(x-(CX-rad*.55),y-(CY-rad*.42))<14)return{k:"c",t,r:0};return{k:"b",t,r:0}}
 if(d<ro)return{k:"m",t,r:(d-rad)/(ro-rad),d};
 const pc=o.peri||0;if(d<ro+3+pc&&!arc(t,116,244))return{k:pc&&d>ro+1?"p":"f",t,r:1};
 /* 右心室 */
 const u=(x-(CX-64))/56,v=(y-(CY+3))/62,e=u*u+v*v;if(e<1)return{k:"b",t,r:0,rv:1};if(e<1.13)return{k:"rm",t,r:.5};if(e<1.24)return{k:"f",t,r:1};
 const th=Math.hypot((x-150)/178,(y-160)/142);if(th>1.02)return{k:"a"};if(th>.985)return{k:"s"};if(th>.9)return{k:"f"};if(th>.845)return{k:"w"};
 if(y>226+10*Math.sin((x-40)/50)&&x<215)return{k:"l"};if(y>232&&x>=215)return{k:"b",sp:1};return{k:"a",lung:1}}}
function paint(cv,o,f,noise=7){cv.width=W;cv.height=H;const g=cv.getContext("2d"),im=g.createImageData(W,H),G=geo(o),n1=field(o.seed||5,40),R=rng((o.seed||5)+99);
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){let c;const X=140+(x-150)/1.32,Y=145+(y-135)/1.32,q=G(X,Y),n=n1(X*.16,Y*.16);c=f(q,n,x,y);const e=(R()+R()-1)*noise,i=(y*W+x)*4;if(typeof c==="number")c=[c,c,c];im.data[i]=cl(c[0]+e,0,255);im.data[i+1]=cl(c[1]+e,0,255);im.data[i+2]=cl(c[2]+e,0,255);im.data[i+3]=255}
 g.putImageData(im,0,0);if(o.mark){g.font="600 13px sans-serif";g.fillStyle="#ffe08a";g.textAlign="center";g.fillText("前壁",CX,CY-76);g.fillText("下壁",CX,CY+86);g.fillText("側壁",CX+92,CY+4);g.fillText("右心室",CX-92,CY+4)}}
const BODY={f:70,s:60,w:55,l:62,a:6,rm:60,c:40,p:70};
/* 電影影像 */
const cine=(cv,o)=>paint(cv,o,q=>q.k==="b"?q.sp?120:205:q.k==="m"?78:q.k==="c"?74:q.k==="f"?185:q.k==="l"?95:q.k==="p"?60:BODY[q.k]??10);
/* 延遲顯影：T1（毫秒）為教學設定值。ti 反轉時間，psir 是否保留正負號 */
const T1={m:470,s:270,b:330,c:820,f:250,amy:330};
const ir=(t,ti)=>1-2*Math.exp(-ti/t);
function lge(cv,o){const ti=o.ti??326,a=o.pat==="amy",z=ir(a&&o.ti==null?400:T1.m,ti),show=(v)=>o.psir?cl(18+(v-z)*330,4,245):cl(Math.abs(v)*300+6,4,245);
 paint(cv,o,(q,n)=>{let v;const th=o.thr;
  if(q.k==="m"||q.k==="rm"){let s=q.pap||q.k==="rm"?0:scar(o,q.t,q.r,n);if(s<0)v=ir(o.ti>450?800:520,ti);else{s=cl(s,0,1);v=ir(1/((1-s)/(a?400:T1.m)+s/T1.s),ti)}}
  else if(q.k==="b")v=ir(a?400:q.sp?900:o.dark?T1.m:T1.b,ti);else if(q.k==="c")v=ir(T1.c,ti);else if(q.k==="f"||q.k==="s")v=ir(T1.f,ti)*.8;else if(q.k==="p")v=o.peri&&o.lit?ir(T1.s,ti):ir(900,ti);else if(q.k==="l")v=ir(420,ti);else if(q.k==="w")v=ir(480,ti);else return 7;
  return show(v)},o.psir?7:9)}
/* T2 加權：edema 為同一分布的水腫 */
const t2=(cv,o)=>paint(cv,o,(q,n)=>{if(q.k==="m"){const s=q.pap?0:Math.abs(scar({...o,mvo:false,tm:Math.min(1,(o.tm??.5)+.35)},q.t,q.r,n));return 70+(o.edema?s*125:0)}if(q.k==="b")return q.sp?190:16;if(q.k==="f")return 26;if(q.k==="p")return o.lit?190:60;if(q.k==="rm")return 66;if(q.k==="l")return 50;if(q.k==="w")return 48;return 7});
/* 定量圖：v 為正規化數值 0–1，用冷到暖色表示 */
const ramp=v=>{v=cl(v,0,1);const P=[[24,40,110],[36,120,170],[90,175,110],[240,205,80],[215,70,45]],i=Math.min(3,v*4|0),f=v*4-i;return P[i].map((a,k)=>a+(P[i+1][k]-a)*f)};
const map=(cv,o)=>paint(cv,o,(q,n)=>{if(q.k==="m"||q.k==="rm"){const s=o.pat&&!q.pap?Math.abs(scar({...o,mvo:false},q.t,q.r,n)):1;return ramp(.45+(o.dv||0)*s+(n-.5)*.07)}if(q.k==="b")return ramp(o.blood??.86);if(q.k==="f")return ramp(.1);if(q.k==="l")return ramp(.3);if(q.k==="a")return[10,12,18];return ramp(.4)},5);
/* 首次通過灌流：t 為心跳數。kind: none ischemia infarct rim micro */
const up=(t,a,b)=>ss(a,b,t);
function perf(cv,o){const t=o.t,rv=up(t,3,7)*(1-.45*up(t,9,16)),lv=up(t,8,13)*(1-.45*up(t,16,26)),base=up(t,11,20),st=o.phase==="stress",late=up(t,20,48);
 paint(cv,o,(q,n)=>{if(q.k==="b")return q.sp?40:20+210*(q.rv?rv:lv);
  if(q.k==="m"||q.k==="rm"){let s=base;const r=q.r;if(q.k==="m"&&!q.pap){
    if(o.kind==="ischemia"&&st)s*=1-aw(q.t,198,282)*(1-ss(.5,.85+.0*t,r+.35*late))*(1-.75*late);
    if(o.kind==="infarct")s*=1-.8*aw(q.t,198,282)*(1-ss(.45,.65,r))*(1-.45*late);
    if(o.kind==="micro"&&st)s*=1-.8*(1-ss(.25,.6,r+.3*late))*(1-.6*late);
    if(o.kind==="rim"&&r<.13&&(Math.abs(((q.t-90)%360+540)%360-180)<34||Math.abs(((q.t-270)%360+540)%360-180)<34)){const k=up(t,8,12)*(1-up(t,15,21))*(st?1:.75);return cl(16+120*s*(1-k)-12*k,2,255)}}
   return 16+128*s}
  return q.k==="l"?24+40*late:q.k==="a"?5:22},8)}
/* 相位對比：流速影像，含超過上限的翻轉 */
const wrap=(v,venc)=>((v+venc)%(2*venc)+2*venc)%(2*venc)-venc;
function flow(cv,o){paint(cv,{...o,nopap:1},()=>0,0);const g=cv.getContext("2d"),im=g.createImageData(W,H),R=rng(8),sc=b=>128+b*120;
 for(let y=0;y<H;y++)for(let x=0;x<W;x++){const a=Math.hypot(x-120,y-118)/54,d=Math.hypot(x-205,y-205)/30;let v;if(a<1){const p=o.v*(1-Math.pow(a,4)*.85);v=sc(wrap(p,o.venc)/o.venc)+(R()-.5)*12}else if(d<1){v=sc(wrap(-o.v*.55*(1-d**4*.85),o.venc)/o.venc)+(R()-.5)*12}else{const th=Math.hypot((x-150)/150,(y-140)/128);v=th>1||Math.hypot((x-250)/60,(y-110)/70)<1||Math.hypot((x-36)/44,(y-120)/70)<1?128+(R()-.5)*230:128+(R()-.5)*10}
  const i=(y*W+x)*4;im.data[i]=im.data[i+1]=im.data[i+2]=cl(v,0,255);im.data[i+3]=255}
 g.putImageData(im,0,0);g.font="600 13px sans-serif";g.fillStyle="#ffe08a";g.textAlign="center";g.fillText("升主動脈",120,52);g.fillText("降主動脈",205,252)}
/* 主動脈流速波形（每秒公分），rf 逆流比例 */
const wave=(p,pk,rf)=>p<.36?pk*Math.pow(Math.sin(Math.PI*p/.36),1.15):p<.4?-pk*.1:-pk*rf*.66*Math.exp(-Math.max(0,p-.45)*.5)*(rf>.02?1:0);
const svg=(h,w=316)=>`<svg class="dg" viewBox="0 0 ${w} 190" role="img" aria-label="示意曲線">${h}</svg>`;
function flowSVG(pk,rf,venc){const X=p=>44+p*256,Y=v=>100-v/Math.max(pk,venc)*78,P=f=>Array.from({length:129},(_,i)=>i/128).map(p=>[X(p),Y(f(p))]);const t=P(p=>wave(p,pk,rf)),a=P(p=>wrap(wave(p,pk,rf),venc));
 return svg(`<path d="M44 14V180M44 100H304" fill="none" stroke="var(--mut)"/><path d="M44 ${Y(venc)}H304M44 ${Y(-venc)}H304" stroke="var(--v)" stroke-dasharray="4 4"/><text x="302" y="${Y(venc)-5}" text-anchor="end">VENC ${venc}</text><polyline points="${t.map(p=>p.join()).join(" ")}" fill="none" stroke="var(--mut)" stroke-width="1.6" stroke-dasharray="5 4"/>${a.map(p=>`<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="1.9" fill="var(--acc)"/>`).join("")}<text x="38" y="104" text-anchor="end">0</text><text x="304" y="186" text-anchor="end">一個心動週期</text>`)}
/* 反轉恢復曲線 */
function irSVG(ti,L){const X=t=>44+t/900*256,Y=v=>100-v*74,c={m:"var(--mut)",s:"var(--acc)",b:"var(--v)",c:"var(--f)"};return svg(`<path d="M44 14V180M44 100H304" fill="none" stroke="var(--mut)"/><line x1="${X(ti)}" x2="${X(ti)}" y1="18" y2="176" stroke="var(--ink)"/>${L.map(k=>`<polyline fill="none" stroke="${c[k]}" stroke-width="2.4" points="${Array.from({length:61},(_,i)=>i*15).map(t=>X(t).toFixed(1)+","+Y(ir(T1[k],t)).toFixed(1)).join(" ")}"/>`).join("")}<text x="38" y="104" text-anchor="end">0</text><text x="304" y="186" text-anchor="end">TI 0–900 ms</text>`)}
/* 17 節牛眼圖 */
function bull(hit,lab=1){const C=130,P=(r,a)=>[C+r*Math.cos(a/57.2958),C-r*Math.sin(a/57.2958)],seg=(n,r0,r1,a0,a1)=>{const[x0,y0]=P(r1,a0),[x1,y1]=P(r1,a1),[x2,y2]=P(r0,a1),[x3,y3]=P(r0,a0),[tx,ty]=P((r0+r1)/2,(a0+a1)/2),T=[1,2,7,8,13,14,17].includes(n)?0:[3,4,9,10,15].includes(n)?1:2;return`<path d="M${x0} ${y0}A${r1} ${r1} 0 0 0 ${x1} ${y1}L${x2} ${y2}A${r0} ${r0} 0 0 1 ${x3} ${y3}Z" class="sg t${T}${hit&&hit.includes(n)?" hit":""}"/><text x="${tx}" y="${ty+5}" text-anchor="middle">${n}</text>`};
 let h="";[[1,60],[2,120],[3,180],[4,240],[5,300],[6,0]].forEach(([n,a])=>{h+=seg(n,86,122,a,a+60);h+=seg(n+6,52,86,a,a+60)});[[13,45],[14,135],[15,225],[16,315]].forEach(([n,a])=>h+=seg(n,22,52,a,a+90));h+=`<circle cx="130" cy="130" r="22" class="sg t0${hit&&hit.includes(17)?" hit":""}"/><text x="130" y="135" text-anchor="middle">17</text>`;
 return`<svg class="bull" viewBox="0 0 260 260" role="img" aria-label="左心室 17 節牛眼圖">${h}</svg>`}
return{W,H,cine,lge,t2,map,perf,flow,flowSVG,irSVG,bull,T1,wrap,wave}})();
