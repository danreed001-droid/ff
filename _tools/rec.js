const {chromium}=require('playwright');const fs=require('fs');const {execFileSync}=require('child_process');
const path=require('path');const D=path.join(__dirname,'../portfolio/'),C=path.join(__dirname,'frames/');
const CURSOR=`(()=>{const add=()=>{if(document.getElementById('__cur'))return;const c=document.createElement('div');c.id='__cur';c.style.cssText='position:fixed;left:0;top:0;width:22px;height:22px;z-index:2147483647;pointer-events:none;transform:translate(-100px,-100px);transition:none';c.innerHTML='<svg width="22" height="22" viewBox="0 0 24 24" style="width:22px!important;height:22px!important;max-width:none!important;display:block"><path d="M4 2l15 9-6.5 1.6L9.6 19z" fill="#fff" stroke="#111" stroke-width="1.4" stroke-linejoin="round"/></svg>';document.documentElement.appendChild(c);const r=document.createElement('div');r.id='__rip';r.style.cssText='position:fixed;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;border:3px solid #ffc933;z-index:2147483646;pointer-events:none;opacity:0';document.documentElement.appendChild(r);
addEventListener('mousemove',e=>{c.style.transform='translate('+(e.clientX-3)+'px,'+(e.clientY-2)+'px)'},true);
addEventListener('mousedown',e=>{r.style.left=e.clientX+'px';r.style.top=e.clientY+'px';r.animate([{opacity:.9,transform:'scale(.4)'},{opacity:0,transform:'scale(1.4)'}],{duration:500,easing:'ease-out'})},true);};
if(document.readyState==='loading')addEventListener('DOMContentLoaded',add);else add();})();`;
async function record(name,file,opts,script){
 const b=await chromium.launch();const ctx=await b.newContext({viewport:{width:1280,height:800},colorScheme:opts.scheme||'dark'});
 await ctx.addInitScript(CURSOR);const p=await ctx.newPage();
 await p.goto('file://'+D+'demos/'+file);await p.waitForTimeout(2500);
 if(opts.pre)await opts.pre(p);
 await p.mouse.move(640,400);await p.waitForTimeout(300);
 const dir=C+name+'/';fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
 const s=await ctx.newCDPSession(p);const frames=[];
 s.on('Page.screencastFrame',async f=>{const i=frames.length;fs.writeFileSync(dir+String(i).padStart(5,'0')+'.jpg',Buffer.from(f.data,'base64'));frames.push(f.metadata.timestamp);try{await s.send('Page.screencastFrameAck',{sessionId:f.sessionId})}catch(e){}});
 await s.send('Page.startScreencast',{format:'jpeg',quality:88,maxWidth:1280,maxHeight:800,everyNthFrame:1});
 const t0=Date.now()/1000;
 const H={
  wait:ms=>p.waitForTimeout(ms),
  async to(sel,{dx=0.5,dy=0.5,steps=22,click=true,pause=900}={}){const el=typeof sel==='string'?p.locator(sel).first():sel;await el.scrollIntoViewIfNeeded().catch(()=>{});const bb=await el.boundingBox();if(!bb)throw new Error('no box '+sel);await p.mouse.move(bb.x+bb.width*dx,bb.y+bb.height*dy,{steps});await p.waitForTimeout(150);if(click){await p.mouse.down();await p.mouse.up();await el.dispatchEvent('click').catch(()=>{});}await p.waitForTimeout(pause);},
  async move(x,y,steps=20,pause=300){await p.mouse.move(x,y,{steps});await p.waitForTimeout(pause)},
  async scroll(y,ms=1400){await p.evaluate(([y,ms])=>new Promise(r=>{const s=scrollY,d=y-s,t0=performance.now();const f=t=>{const k=Math.min(1,(t-t0)/ms),e=k<.5?2*k*k:1-Math.pow(-2*k+2,2)/2;scrollTo(0,s+d*e);k<1?requestAnimationFrame(f):r()};requestAnimationFrame(f)}),[y,ms]);await p.waitForTimeout(200)},
  p};
 await script(H);
 await p.waitForTimeout(400);await s.send('Page.stopScreencast');await p.waitForTimeout(300);
 const end=Date.now()/1000;
 // concat list with per-frame durations
 let L='';for(let i=0;i<frames.length;i++){L+=`file '${dir}${String(i).padStart(5,'0')}.jpg'\nduration ${Math.max(0.02,Math.min(4,(i+1<frames.length?frames[i+1]:frames[i]+0.6)-frames[i])).toFixed(3)}\n`;}
 L+=`file '${dir}${String(frames.length-1).padStart(5,'0')}.jpg'\n`;fs.writeFileSync(dir+'list.txt',L);
 const out=D+'clips/'+name+'.mp4';fs.mkdirSync(D+'clips',{recursive:true});
 execFileSync('ffmpeg',['-y','-loglevel','error','-f','concat','-safe','0','-i',dir+'list.txt','-vf','fps=25,scale=1280:-2,format=yuv420p','-c:v','libx264','-preset','slow','-crf','28','-movflags','+faststart','-an',out]);
 execFileSync('ffmpeg',['-y','-loglevel','error','-i',dir+'00000.jpg','-q:v','4',D+'clips/'+name+'.jpg']);
 console.log(name,frames.length,'frames',(frames[frames.length-1]-frames[0]).toFixed(1)+'s',fs.statSync(out).size);
 await b.close();
}
module.exports={record};
