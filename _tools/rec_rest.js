const {record}=require('./rec.js');
(async()=>{
await record('teardown','segment-teardown.html',{pre:async p=>{await p.locator('button[data-theme-btn="dark"]').click().catch(()=>{});await p.waitForTimeout(500)}},async h=>{
 await h.wait(600);
 await h.to('button:has-text("SITE B")');
 await h.to('#sortSel',{click:false,pause:200});await h.p.selectOption('#sortSel',{index:1}).catch(()=>{});await h.wait(1000);
 await h.to('button:has-text("SITE C")',{pause:900});
 await h.move(700,500,15,100);await h.scroll(900,1500);await h.move(500,420,20,500);await h.move(900,380,20,600);
 await h.scroll(1800,1400);await h.move(600,450,20,700);
 await h.scroll(0,1500);
 await h.to('button:has-text("SITE A")',{pause:400});
 await h.to('#sortSel',{click:false,pause:200});await h.p.selectOption('#sortSel',{index:0}).catch(()=>{});await h.wait(600);
});
await record('mkt','marketing-performance.html',{},async h=>{
 await h.wait(600);
 await h.to('.dropdown-check-btn >> nth=0',{pause:1300});
 await h.to('.dropdown-check-btn >> nth=0',{pause:500});
 await h.to('#weekFromSel',{click:false,pause:200});await h.p.selectOption('#weekFromSel',{index:6}).catch(()=>{});await h.wait(1200);
 await h.move(700,500,15,100);await h.scroll(800,1500);await h.move(450,450,25,500);await h.move(850,470,25,600);
 await h.scroll(1700,1400);await h.move(600,400,20,500);await h.move(950,520,20,600);
 await h.scroll(0,1500);
 await h.to('#weekFromSel',{click:false,pause:200});await h.p.selectOption('#weekFromSel',{index:0}).catch(()=>{});await h.wait(700);
});
await record('rev','revenue-dashboard.html',{},async h=>{
 await h.wait(600);
 await h.to('#fMinWeek',{click:false,pause:200});await h.p.fill('#fMinWeek','8');await h.wait(500);
 await h.to('button.btn-primary:has-text("Apply")',{pause:1300});
 await h.move(800,500,15,100);await h.scroll(700,1400);await h.move(600,450,20,600);
 await h.to('#productFilter',{click:false,pause:200});await h.p.selectOption('#productFilter',{index:2}).catch(()=>{});await h.wait(1300);
 await h.scroll(1900,1500);await h.move(500,400,20,500);await h.move(900,500,20,600);
 await h.scroll(0,1500);
 await h.to('#fMinWeek',{click:false,pause:200});await h.p.fill('#fMinWeek','14');await h.to('button.btn-primary:has-text("Apply")',{pause:500});
});
})();
