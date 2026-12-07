const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const root=path.join(__dirname,'../portfolio');
const types={'.html':'text/html','.jpg':'image/jpeg','.svg':'image/svg+xml','.js':'text/javascript','.webmanifest':'application/manifest+json'};
const srv=http.createServer((q,r)=>{let p=decodeURIComponent(q.url.split('?')[0]);if(p.endsWith('/'))p+='index.html';const f=path.join(root,p);fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end();}r.writeHead(200,{'content-type':types[path.extname(f)]||'application/octet-stream'});r.end(d);});}).listen(8765);
(async()=>{const b=await chromium.launch();
for(const [w,h,name] of [[1280,800,'d'],[390,844,'m']]){
 const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:1});const errs=[];
 p.on('pageerror',e=>errs.push('uncaught '+e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));
 await p.goto('http://localhost:8765/');await p.waitForTimeout(2500);
 const sw=await p.evaluate(()=>document.documentElement.scrollWidth);
 const wide=await p.evaluate(()=>[...document.querySelectorAll('body *')].filter(e=>{const r=e.getBoundingClientRect();return r.right>innerWidth+1&&getComputedStyle(e).position!=='fixed'&&!e.closest('.pipe,.scroll-x,.tabs,pre')}).slice(0,8).map(e=>e.tagName+'.'+e.className+' '+Math.round(e.getBoundingClientRect().right)));
 console.log(name,'scrollWidth',sw,'errors',errs,'wide',wide);
 await p.screenshot({path:`chk-${name}.png`,fullPage:true});
 if(name==='d'){await p.click('[data-mode="one"]');await p.click('#tab-mkt');await p.waitForTimeout(600);await p.locator('.frame').screenshot({path:'chk-viewer.png'});}
}
await b.close();srv.close();})();
