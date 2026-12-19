import json,sys,html
OUT=sys.argv[1]
E=html.escape
CSS="""
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;overflow:hidden}
body{background:radial-gradient(ellipse at 50% 42%,#2a2219 0%,#17120d 55%,#0a0806 100%);color:#efe3c8;
 font-family:'Noto Sans Devanagari',sans-serif;position:relative}
.frame{position:absolute;inset:44px;border:1.5px solid rgba(201,162,74,.38)}
.frame:after{content:"";position:absolute;inset:10px;border:1px solid rgba(201,162,74,.16)}
.wrap{position:absolute;inset:110px 150px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.serif{font-family:'Noto Serif Devanagari',serif}
.kicker{font-size:36px;color:#c9a24a;margin-bottom:34px}
.title{font-family:'Noto Serif Devanagari',serif;font-weight:700;font-size:96px;line-height:1.35}
.sh{font-family:'Noto Serif Devanagari',serif;font-size:70px;line-height:1.6;color:#f4e6c4}
.src{position:absolute;bottom:78px;left:0;right:0;text-align:center;font-size:30px;color:#b79b63}
.rule{width:180px;height:2px;background:linear-gradient(90deg,transparent,#c9a24a,transparent);margin:34px auto}
.tr{font-size:38px;line-height:1.6;color:#d9ccb0;max-width:1450px}
.row{display:flex;gap:56px;justify-content:center;align-items:stretch;width:100%}
.box{flex:1;border:1.5px solid rgba(201,162,74,.5);background:rgba(255,240,210,.035);padding:44px 40px;display:flex;flex-direction:column;justify-content:center}
.box h2{font-family:'Noto Serif Devanagari',serif;font-size:56px;color:#f4e6c4;font-weight:700;margin-bottom:18px}
.box p{font-size:36px;line-height:1.55;color:#d9ccb0}
.q{font-family:'Noto Serif Devanagari',serif;font-size:62px;line-height:1.5}
.gold{color:#c9a24a}.red{color:#c8644f}
.small{font-size:30px;color:#b79b63}
"""
def page(body): return f"<!DOCTYPE html><html lang='hi'><head><meta charset='utf-8'><style>{CSS}</style></head><body><div class='frame'></div>{body}</body></html>"
C={}
C['S07']="<div class='wrap'><div class='row' style='align-items:center'><div class='title' style='flex:1'>सत्यकाम</div><div class='title gold' style='font-size:140px'>?</div><div class='title' style='flex:1'>एकलव्य</div></div></div>"
C['S08']="<div class='wrap'><div class='kicker'>कालजयी भारत</div><div class='title' style='font-size:92px'>चार वर्ण : कोई छोटा नहीं, कोई बड़ा नहीं?</div></div><div class='src'>प्राचीन घटनाओं के दृश्य कलात्मक पुनर्निर्माण हैं।</div>"
C['S16']="<div class='wrap'><div class='kicker'>जाँचने योग्य ऐतिहासिक भेद</div><div class='row' style='align-items:center'><div class='box' style='flex:0 0 520px;height:300px'><h2 style='font-size:96px;margin:0'>वर्ण</h2></div><div class='title gold' style='font-size:110px'>= ?</div><div class='box' style='flex:0 0 520px;height:300px'><h2 style='font-size:96px;margin:0'>जाति</h2></div></div></div>"
def body(stage):
    parts=[('मुख','ब्राह्मण',260),('भुजाएँ','राजन्य',420),('जंघाएँ','वैश्य',640),('चरण','शूद्र',860)]
    fig="""<svg width='1920' height='1080' style='position:absolute;inset:0'><g fill='none' stroke='#c9a24a' stroke-opacity='.75' stroke-width='3' stroke-linecap='round'>
<circle cx='960' cy='240' r='70'/><path d='M960 310 L960 330'/><path d='M880 340 Q960 320 1040 340 L1060 600 Q960 620 860 600 Z'/>
<path d='M880 345 L800 470 L770 600'/><path d='M1040 345 L1120 470 L1150 600'/>
<path d='M900 605 L880 760 L870 900'/><path d='M1020 605 L1040 760 L1050 900'/><path d='M870 900 L825 915'/><path d='M1050 900 L1095 915'/></g>"""
    hl={1:(960,265,'ellipse',38,22),2:(1100,450,'arm',0,0),3:(960,690,'thigh',0,0),4:(960,905,'feet',0,0)}
    out=fig
    for i,(a,v,y) in enumerate(parts,1):
        if i<=stage:
            ly={1:262,2:450,3:700,4:905}[i]
            out+=f"<circle cx='{ {1:960,2:1120,3:960,4:960}[i]}' cy='{ly}' r='{ {1:34,2:46,3:70,4:62}[i]}' fill='#c9a24a' fill-opacity='.18' stroke='#e6c26a' stroke-width='3'/>"
            out+=f"<line x1='1180' y1='{ly}' x2='1290' y2='{ly}' stroke='#c9a24a' stroke-width='2'/>"
            out+=f"<text x='1310' y='{ly+16}' font-family='Noto Serif Devanagari' font-size='46' fill='#f4e6c4'>{a} — {v}</text>"
    out+="</svg>"
    return out+"<div class='src'>ऋग्वेद 10.90.12 · प्रतीकात्मक रेखाचित्र</div>"
for k in range(1,5): C[f'S21_{k}']=body(k)
C['S22']="<div class='wrap'><div class='row'><div class='box'><h2>परस्पर-निर्भरता का रूपक?</h2></div><div class='box'><h2>पदानुक्रम की कल्पना?</h2></div></div><div class='rule'></div><div class='tr'>मन्त्र के शब्द · उसका प्रसंग · बाद के भाष्य · धर्मशास्त्रीय साहित्य — सब साथ पढ़ना होगा</div></div>"
#cols=[('ब्राह्मण','शम, दम, तप, शौच, क्षान्ति, आर्जव, ज्ञान, विज्ञान, आस्तिक्य','18.42'),('क्षत्रिय','शौर्य, तेज, धृति, दाक्ष्य, युद्ध से न भागना, दान, ईश्वरभाव','18.43'),('वैश्य','कृषि, गोरक्ष्य, वाणिज्य','18.44'),('शूद्र','परिचर्यात्मक कर्म','18.44')]
C['S32']="<div class='wrap'><div class='kicker'>दो अलग व्याख्याएँ</div><div class='row' style='height:520px'><div class='box'><h2>शंकराचार्य का भाष्य</h2><p>सत्यभाषण — ब्राह्मणत्व का संकेत</p><p class='small' style='margin-top:20px'>छान्दोग्य उपनिषद् 4.4.5, शांकरभाष्य</p></div><div class='box'><h2>आधुनिक नैतिक पाठ</h2><p>जन्म से परे सत्य और नैतिकता</p></div></div></div>"
rat=['सेनानी','पुरोहित','राजा का अपना घर','महिषी','सूत','ग्रामणी','क्षत्ता','संग्रहीता','भागदुघ','अक्षावाप और गोविकर्त','पालागल']
items="".join(f"<div style='font-family:Noto Serif Devanagari;font-size:46px;padding:14px 0;border-bottom:1px solid rgba(201,162,74,.22);display:flex;gap:24px'><span class='gold' style='width:60px;text-align:right'>{i}</span><span>{r}</span>"+("<span class='small' style='margin-left:auto;align-self:center'>“वैश्यो वै ग्रामणीः”</span>" if r=='ग्रामणी' else "")+"</div>" for i,r in enumerate(rat,1))
C['S48']=f"<div class='wrap' style='inset:90px 300px 140px'><div class='kicker' style='margin-bottom:16px'>राजसूय — राजा क्रम से इन रत्नियों के घर जाकर हवि देता है</div><div style='width:1100px;column-count:2;column-gap:80px;text-align:left'>{items}</div><div class='tr' style='margin-top:26px'>कुल ग्यारह “रत्न”</div></div><div class='src'>शतपथ ब्राह्मण 5.3.1.1–12</div>"
C['S49']="<div class='wrap'><div class='row' style='height:360px'><div class='box'><h2>अनुष्ठानिक प्रतिष्ठा</h2></div><div class='box'><h2>वास्तविक प्रशासनिक शक्ति</h2></div><div class='box'><h2>सामाजिक सम्मान</h2></div></div><div class='rule'></div><div class='q gold'>तीन अलग प्रश्न</div></div>"
C['S53']="<div class='wrap'><div class='row' style='height:380px'><div class='box'><h2>विधान</h2><p>लेखक क्या उचित मानता था</p></div><div class='title gold' style='align-self:center;font-size:110px'>≠</div><div class='box'><h2>व्यवहार</h2><p>हर जगह क्या हुआ</p></div></div></div>"
C['S58']="<div class='wrap'><div class='row' style='height:420px'><div class='box' style='border-color:rgba(150,180,110,.6);background:rgba(120,150,80,.07)'><h2>युधिष्ठिर</h2><p>आचरण का विमर्श</p><p class='small' style='margin-top:14px'>महाभारत 3.177</p></div><div class='box' style='border-color:rgba(160,160,160,.5);background:rgba(160,160,160,.05)'><h2>एकलव्य</h2><p>पहचान से अस्वीकृति</p><p class='small' style='margin-top:14px'>महाभारत 1.123</p></div></div><div class='rule'></div><div class='tr'>महाकाव्यीय कथा · नैतिक आदर्श · सामाजिक इतिहास — तीन अलग स्तर</div></div>"
dots="".join("<span style='display:inline-block;width:14px;height:14px;border-radius:50%;background:#c9a24a;opacity:.55;margin:7px'></span>" for _ in range(120))
C['S65']=f"<div class='wrap'><div class='kicker' style='margin-bottom:18px'>वर्ण — 4 श्रेणियाँ</div><div class='row' style='gap:30px;height:140px;width:1100px'>"+"".join("<div class='box' style='padding:0'></div>" for _ in range(4))+f"</div><div class='kicker' style='margin:46px 0 10px'>जातियाँ — असंख्य</div><div style='width:1300px;line-height:0'>{dots}</div><div class='rule'></div><div class='tr'>विवाह · पेशा · क्षेत्र · भूमि · सत्ता · धार्मिक संस्थाएँ</div></div>"
st="text-decoration:line-through;text-decoration-color:#c8644f;text-decoration-thickness:5px"
C['S71']=f"<div class='wrap'><div class='q' style='{st}'>अंग्रेज़ों ने जाति बनाई</div><div class='small' style='margin:8px 0 50px'>इतिहास का सरलीकरण</div><div class='q' style='{st}'>औपनिवेशिक शासन ने कुछ नहीं बदला</div><div class='small' style='margin-top:8px'>अधूरा निष्कर्ष</div></div><div class='src'>N. Dirks, Castes of Mind (2001) · S. Bayly, Caste, Society and Politics in India (1999)</div>"
for n,a,t in [('S73','14','कानून के समक्ष समानता'),('S74','15','कुछ आधारों पर भेदभाव का निषेध'),('S75','16','सार्वजनिक रोजगार में अवसर की समानता'),('S76','17','अस्पृश्यता का उन्मूलन')]:
    C[n]=f"<div class='wrap'><div class='kicker' style='font-size:44px'>भारत का संविधान</div><div class='title' style='font-size:130px'>अनुच्छेद {a}</div><div class='rule'></div><div class='q'>{t}</div></div><div class='src'>आशय · पूरा पाठ: भारत का संविधान, भाग 3</div>"
C['S83']="<div class='wrap'><div class='title' style='font-size:120px'>कालजयी भारत</div><div class='rule'></div><div class='q' style='font-size:54px;color:#d9ccb0'>इतिहास को समझिए, प्रमाणों के साथ</div></div>"

OCSS="html,body{background:transparent!important}"
def ov(lines,src):
    sh="<br>".join(lines)
    return f"<div style='position:absolute;left:0;right:0;bottom:0;height:430px;background:linear-gradient(to bottom,rgba(8,6,4,0) 0%,rgba(8,6,4,.62) 38%,rgba(8,6,4,.82) 100%)'></div><div style='position:absolute;left:120px;right:120px;bottom:96px;text-align:center'><div class='sh' style='font-size:54px;line-height:1.55;text-shadow:0 2px 10px rgba(0,0,0,.8)'>{sh}</div><div style='font-size:28px;color:#d6b56a;margin-top:12px;text-shadow:0 2px 8px #000'>{src}</div></div>"
O={}
O['S03_shloka']=ov(['नाहमेतद्वेद तात यद्गोत्रस्त्वमसि … जबाला तु नामाहमस्मि सत्यकामो नाम त्वमसि'],'छान्दोग्य उपनिषद् 4.4.2')
O['S12_shloka']=ov(['… हत्वी दस्यून्प्रार्यं वर्णमावत्'],'ऋग्वेद 3.34.9')
O['S17_shloka']=ov(['ब्राह्मणोऽस्य मुखमासीद् बाहू राजन्यः कृतः।','ऊरू तदस्य यद्वैश्यः पद्भ्यां शूद्रो अजायत॥'],'ऋग्वेद 10.90.12 (पुरुषसूक्त)')
O['S23_shloka_a']=ov(['चातुर्वर्ण्यं मया सृष्टं गुणकर्मविभागशः।'],'भगवद्गीता 4.13')
O['S23_shloka_b']=ov(['शमो दमस्तपः शौचं क्षान्तिरार्जवमेव च।','ज्ञानं विज्ञानमास्तिक्यं ब्रह्मकर्म स्वभावजम्॥'],'भगवद्गीता 18.42')
O['S24_shloka_a']=ov(['शौर्यं तेजो धृतिर्दाक्ष्यं युद्धे चाप्यपलायनम्।','दानमीश्वरभावश्च क्षात्रं कर्म स्वभावजम्॥'],'भगवद्गीता 18.43')
O['S24_shloka_b']=ov(['कृषिगौरक्ष्यवाणिज्यं वैश्यकर्म स्वभावजम्।','परिचर्यात्मकं कर्म शूद्रस्यापि स्वभावजम्॥'],'भगवद्गीता 18.44')
O['S28_shloka']=ov(['शूद्रस्य द्विजातिशुश्रूषा वार्त्ता कारुकुशीलवकर्म च'],'कौटिल्य अर्थशास्त्र 1.3.8')
O['S29_shloka']=ov(['समिधं सोम्याहर। उप त्वा नेष्ये न सत्यादगा इति'],'छान्दोग्य उपनिषद् 4.4.5')
O['S36_shloka']=ov(['ये धीवानो रथकाराः कर्मारा ये मनीषिणः'],'अथर्ववेद 3.5.6')
O['S47_shloka']=ov(['वैश्यो वै ग्रामणीः'],'शतपथ ब्राह्मण 5.3.1.6')
O['S50_shloka_a']=ov(['अथ हास्य वेदमुपशृण्वतस्त्रपुजतुभ्यां श्रोत्रप्रतिपूरणम्','उदाहरणे जिह्वाच्छेदो धारणे शरीरभेदः'],'गौतम धर्मसूत्र 12.4–6')
O['S50_shloka_b']=ov(['शतं ब्राह्मणमाक्रुश्य क्षत्रियो दण्डमर्हति।','वैश्योऽप्यर्धशतं द्वे वा शूद्रस्तु वधमर्हति॥'],'मनुस्मृति 8.267')
O['S55_shloka']=ov(['सत्यं दानं क्षमा शीलमानृशंस्यं दमो घृणा।','दृश्यन्ते यत्र नागेन्द्र स ब्राह्मण इति स्मृतः॥'],'महाभारत 3.177.16')
O['S57_shloka']=ov(['न स तं प्रतिजग्राह नैषादिरिति चिन्तयन्।','शिष्यं धनुषि धर्मज्ञस्तेषामेवान्ववेक्षया॥'],'महाभारत 1.123.11')
import os
os.makedirs(OUT+'/html',exist_ok=True)
for k,v in C.items(): open(f'{OUT}/html/{k}.html','w').write(page(v))
for k,v in O.items(): open(f'{OUT}/html/{k}.html','w').write(page(v).replace('<div class=\'frame\'></div>','').replace('</style>',OCSS+'</style>'))
json.dump(sorted(C)+sorted(O),open(OUT+'/list.json','w'))
print(len(C))
