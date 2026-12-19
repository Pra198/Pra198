const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const d=process.argv[2],o=process.argv[3];const L=JSON.parse(fs.readFileSync(d+'/list.json'));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
for(const k of L){await p.goto('file://'+d+'/html/'+k+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:o+'/'+k+'.png',omitBackground:k.includes('shloka')});}
await b.close();})();
