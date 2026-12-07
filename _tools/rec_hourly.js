const {record}=require('./rec.js');
record('hourly','hourly-spend.html',{pre:async p=>{await p.evaluate(()=>document.querySelector('.bfr-filters').style.position='static')}},async h=>{
 await h.wait(700);
 await h.to('button[data-site="Site A"]');
 await h.to('button[data-site="Site C"]');
 await h.to('button[data-site="all"]',{pause:700});
 await h.to('text=Add days together',{pause:600});
 await h.to('.bfr-tile >> nth=4',{pause:500});
 await h.to('.bfr-tile >> nth=5',{pause:1000});
 await h.to('text=One day',{pause:700});
 await h.move(700,500,15,200);
 await h.scroll(await h.p.evaluate(()=>document.querySelector('#sites').getBoundingClientRect().top+scrollY-20),1600);
 await h.move(420,560,25,500);await h.move(560,560,25,600);
 await h.to('text=By hour >> nth=0',{pause:1100});
 await h.to('text=Running >> nth=0',{pause:500});
 await h.scroll(0,1500);await h.wait(500);
});
