# पायलट v4 — पहले 2 मिनट (Cold Open), सिनेमाई ढंग से
**कालजयी भारत · धनवन्तरि कुमार शर्मा · 18-12-2026**
**स्थिति:** परीक्षण-पायलट। पूरी फ़िल्म इसी ढंग से तभी बनेगी, जब आप इसे Flow में बनाकर देखें और यह आपको बाँध ले (CLAUDE.md नियम 9.2: पायलट पहले)।

---

## 1. पिछले संस्करण क्यों फीके थे (मेरी ग़लतियाँ)
| समस्या | पहले क्या था | अब क्या होगा |
|---|---|---|
| कट बहुत कम | 16 मिनट में केवल 65 शॉट, यानी एक शॉट औसतन 15 सेकंड। यह स्लाइड-शो जैसा लगता है। | 2 मिनट में 26 शॉट, तनाव में 2–3 सेकंड के कट। एक 8 सेकंड की क्लिप से 2–3 कट। |
| शुरुआत धीमी | "भोर का समय है…" से शुरू, कहानी का दाँव 1 मिनट बाद। | पहले 10 सेकंड में ही सबसे तीखा क्षण: धनुष की डोरी, मिट्टी की मूर्ति, अँधेरा। |
| चित्र केवल वाचन दोहराते थे | जो बोला गया, वही दिखाया गया। | दृश्य अपनी कहानी कहे: पास के ब्योरे (हाथ, आँख, मिट्टी, धुआँ), दृश्य-मिलान (match cut), प्रतिक्रिया। |
| कहानी 2 मिनट में छूट जाती थी | दोनों बालक केवल शुरू और अन्त में थे, बीच में व्याख्यान। | **दोनों बालक पूरी फ़िल्म चलाएँगे।** इतिहास की बातें उनकी कहानी के बीच छोटे विराम बनेंगी। |
| prompt "स्थिर झाँकी" जैसे | "खड़ा है, देखता है, मुस्कुराता है" | हर prompt में एक ही ठोस क्रिया, अग्रभूमि की वस्तु, प्रकाश का स्रोत और कैमरे की प्रेरित गति। |
| ग्रन्थ के सबसे सिनेमाई ब्योरे छूट गए | एकलव्य: "हिरण-चर्म, बेल से बँधे बाल" (मेरी कल्पना) | ग्रन्थ के अनुसार: मिट्टी से सना शरीर, जटाएँ, काला मृगचर्म, छाल का वस्त्र (महाभारत 1.123.18, 30)। |

**ईमानदारी की बात:** मैं वीडियो देख नहीं सकता। मैंने आज तक अपना कोई भी लिखा prompt बनकर चलता हुआ नहीं देखा। फ़िल्म का असली "मज़ा" तीन चीज़ों से आता है: कट की लय, संगीत और ध्वनि, और रंग। ये तीनों VN में आपके हाथ में हैं। इसलिए इस पायलट में हर शॉट के साथ कट, ध्वनि और संगीत का निर्देश भी लिखा है।

---

## 2. पूरी फ़िल्म का नया ढाँचा: "दो बालक, दो जंगल" (सुझाव, स्वीकृति हेतु)
दोनों कहानियाँ आपस में बुनी जाएँगी। एक दृश्य सत्यकाम का, फिर एक एकलव्य का। हर अध्याय किसी अधूरे सवाल पर रुकेगा।

| अध्याय | सत्यकाम (छान्दोग्य 4.4–4.9) | एकलव्य (महाभारत 1.123.10–39) | बीच का छोटा "इतिहास-विराम" (≤ 60 सेकंड) |
|---|---|---|---|
| 1. द्वार | गोत्र का प्रश्न, माँ का सच, स्वीकार | "निषाद है" सोचकर लौटाया गया | वर्ण क्या था, जाति क्या (सबसे सरल रूप में) |
| 2. अकेले जंगल में | 400 दुबली गायें, वचन: "हज़ार हुए बिना नहीं लौटूँगा"; बरसों का प्रवास | मिट्टी से द्रोण की मूर्ति; उसके सामने लगातार अभ्यास | नियम की किताबें क्या कहती थीं (जन्म) |
| 3. प्रकृति गुरु बनी | बैल, अग्नि, हंस, जल-पक्षी, हर शाम नई सीख | कुत्ता, केवल आवाज़ सुनकर सात बाण; राजकुमार दंग | कर्म की आवाज़: युधिष्ठिर, बुद्ध |
| 4. लौटना | हज़ार गायें; गुरु: "तुम ब्रह्मज्ञानी जैसे चमक रहे हो" | अर्जुन की शिकायत; द्रोण जंगल पहुँचे; "दक्षिणा दो" | — |
| 5. चरम | — | दाहिना अँगूठा। हँसते मुख से, बिना सोचे। फिर पहले जैसी फुर्ती नहीं। | मौन |
| 6. आज | दोनों द्वार आज के कक्षा-कक्ष में | | वर्ण से जाति तक, संविधान (बहुत छोटा) |
| 7. समापन | आपका संदेश ज्यों का त्यों | | |

**लक्ष्य-अवधि:** 12–13 मिनट। कसी हुई फ़िल्म 16 मिनट की ढीली फ़िल्म से अधिक देखी जाती है। तथ्य और सन्तुलन वही रहेंगे जो v3 में हैं।

---

## 3. पायलट का वाचन (≈ 200 शब्द, धीमा और नाटकीय, लगभग 2 मिनट)
> [ ] = चुप्पी/ध्वनि; … = छोटा ठहराव। संख्याएँ ElevenLabs में शब्दों में ही लिखें।

[0:00–0:09 — कोई वाचन नहीं। केवल रात के झींगुर, धनुष की डोरी का खिंचना, साँस।]

उसे शिष्य बनाने से… मना कर दिया गया था।
तो वह जंगल लौट गया। मिट्टी से अपने गुरु की मूर्ति बनाई…
और उसी के सामने, अकेला, दिन-रात बाण चलाता रहा।
[डोरी की टंकार]
एक दिन राजकुमारों का शिकारी कुत्ता भौंकता हुआ उस तक आ पहुँचा।
उसने केवल आवाज़ सुनकर… एक साथ सात बाण छोड़े।
[भौंकना एकदम थम जाता है — 2 सेकंड मौन]
कुत्ता उसी हाल में लौटा, उसका मुँह बाणों से भरा था। राजकुमार दंग रह गए।
उनमें सबसे बड़ा धनुर्धर, अर्जुन, चुपचाप अपने गुरु के पास गया।
और फिर गुरु स्वयं उस जंगल में आए…
गुरु-दक्षिणा माँगने।
[काला पर्दा, 1 सेकंड]
उन्होंने क्या माँगा, यह आगे।
[संगीत बदलता है: खुला, शान्त]
उसी देश के एक और जंगल में, एक और बालक था।
उसके साथ चार सौ दुबली, कमज़ोर गायें थीं… और एक वचन:
"जब तक ये हज़ार नहीं होतीं, मैं लौटूँगा नहीं।"
उसे यहाँ तक लाया था एक सवाल: "तुम्हारा गोत्र क्या है?"
जिसका उत्तर उसकी अपनी माँ के पास भी नहीं था।
[ठहराव]
एक से उसका कुल पूछा गया। दूसरे को यह सोचकर लौटा दिया गया कि वह निषाद है।
हज़ारों बरस पुराने ग्रन्थों की ये दो कहानियाँ… आज भी एक सवाल पूछती हैं:
इंसान की पहचान किससे है?
जन्म से… या कर्म से?
[शीर्षक]

**स्रोत (केवल आपके लिए, सब GRETIL से मिलाए गए ✅):**
- "निषाद है, यह सोचकर नहीं लिया": म.भा. 1.123.11।
- मिट्टी की मूर्ति, अभ्यास: 1.123.12–14।
- शिकार, कुत्ता, सात बाण, लौटना, विस्मय: 1.123.15–21। "केवल आवाज़ सुनकर": 1.123.21 "शब्दवेधित्व"।
- अर्जुन का एकान्त में जाना: 1.123.26–28।
- द्रोण का आना, दक्षिणा: 1.123.29–33।
- 400 दुबली गायें, "हज़ार बिना नहीं लौटूँगा", बरसों का प्रवास: छान्दोग्य 4.4.5।
- गोत्र-प्रश्न और माँ का उत्तर: 4.4.1–2।

**जानबूझकर नहीं कहा:** "बरसों तक अभ्यास" (ग्रन्थ में अवधि नहीं) और "बिना देखे" (ग्रन्थ "आवाज़ से बेधना" कहता है)। ढाई हज़ार साल जैसी कोई पक्की तिथि भी नहीं दी, क्योंकि दोनों ग्रन्थों का रचना-काल अलग और विवादित है।

---

## 4. शॉट-दर-शॉट (26 शॉट · 2 मिनट)
**संकेत:** 🎬 = Flow वीडियो-क्लिप (8 से.) · ✂️ = उसी क्लिप का दूसरा कट · 🖤 = काला पर्दा · स्क्रीन पर कोने में छोटा-सा "कलात्मक पुनर्निर्माण · महाभारत की कथा", पहले शॉट से 6 सेकंड तक।

| # | समय | दृश्य (स्क्रीन पर) | कैमरा | ध्वनि / संगीत | कट |
|---|---|---|---|---|---|
| P01 | 0:00–0:03 | पूर्ण अँधेरा; एक युवा आँख खुलती है, आग की परछाईं उसमें | अति-निकट, स्थिर | झींगुर, धीमी साँस | काले से धीरे-धीरे खुलना |
| P02 | 0:03–0:06 | मिट्टी सनी उँगलियाँ डोरी को गाल तक खींचती हैं | अति-निकट, धीमी गति | डोरी की चरमराहट | तेज़ कट |
| P03 | 0:06–0:09 | धुंध में पेड़ के नीचे गुरु की मिट्टी की मूर्ति; सामने एकलव्य की छाया | धीमा push-in | गहरा ड्रोन-स्वर (संगीत आरम्भ) | — |
| P04 | 0:09–0:13 | बाण छूटता है; पेड़ की छाल में धँसा पुराना बाणों का गुच्छा | हाथ की बगल से, whip-pan | **टंकार** + थप | बाण के साथ कट |
| P05 | 0:13–0:17 | अभ्यास-स्थल: ज़मीन पर सैकड़ों टूटे सरकण्डे-बाण, भोर | ऊपर से नीचे crane | पक्षी, हवा | dissolve |
| P06 | 0:17–0:21 | राजकुमारों के रथ जंगल-किनारे से निकलते हैं | नीचा कोण, पहिए पास | पहियों की खड़खड़, घोड़े | — |
| P07 | 0:21–0:24 | शिकारी कुत्ता झाड़ियों के बीच दौड़ता है | ज़मीन के स्तर पर tracking | हाँफना, पत्तों की सरसराहट | — |
| P08 | 0:24–0:27 | कुत्ता रुककर किसी अदृश्य चीज़ पर भौंकता है | मध्यम, कुत्ते के पीछे से | **भौंकना** | — |
| P09 | 0:27–0:30 | एकलव्य की आँखें बन्द; सिर थोड़ा मुड़ता है, सुनता है | अति-निकट | भौंकना (दूर से) | — |
| P10 | 0:30–0:32 | सात बाण एक साथ तर्जनी-मध्यमा के बीच; डोरी छूटती है | अति-निकट, धीमी गति | सात बाणों की "सर्र" | तेज़ कट |
| P11 | 0:32–0:35 | पत्तियों से भरा खाली रास्ता; भौंकना अचानक थमता है | चौड़ा, स्थिर | **2 से. पूर्ण मौन** (संगीत भी रुकता है) | — |
| P12 | 0:35–0:39 | राजकुमार ठिठककर आगे देखते हैं; चेहरे पर अविश्वास (कुत्ता फ़्रेम से बाहर) | धीमा push-in, चेहरों की कतार | हवा; संगीत लौटता है | — |
| P13 | 0:39–0:43 | अर्जुन का चेहरा, आधा छाया में; वह मुँह फेरकर चल देता है | निकट, स्थिर | एक धीमी ताल | — |
| P14 | 0:43–0:47 | अर्जुन, दीपक-प्रकाश में द्रोण से एकान्त में बात करता है (पीठ से) | दरवाज़े के पीछे से झाँकता कैमरा | धीमे स्वर, अस्पष्ट | — |
| P15 | 0:47–0:51 | द्रोण के पैर सूखे पत्तों पर जंगल में बढ़ते हैं; पीछे अर्जुन | नीचा, tracking | पदचाप; संगीत चढ़ता है | — |
| P16 | 0:51–0:55 | एकलव्य दूर से गुरु को आते देखता है; धनुष नीचे करता है | over-the-shoulder, rack focus | संगीत का शिखर | — |
| P17 | 0:55–0:58 | मिट्टी की मूर्ति का चेहरा → **मिलान-कट** → असली द्रोण का वैसा ही चेहरा | निकट, दोनों का एक ही फ़्रेम-स्थान | एक भारी "बूम" | match cut |
| 🖤 | 0:58–1:01 | काला | — | केवल एक साँस; "उन्होंने क्या माँगा, यह आगे।" | — |
| P18 | 1:01–1:06 | खुला घास का मैदान, भोर; दुबली गायों का झुण्ड, धूल में सुनहरी रोशनी | ऊँचा हवाई, धीमा आगे बढ़ना | **संगीत बदलता है:** बाँसुरी, खुला स्वर; गायों की घण्टियाँ नहीं (काल-विरुद्ध हो सकता) | — |
| P19 | 1:06–1:10 | बालक सत्यकाम, हाथ में पतली छड़ी, गायों के पीछे चलता है | पीछे से tracking | खुरों की धीमी आवाज़, रँभाना | — |
| P20 | 1:10–1:14 | उसका हाथ एक कमज़ोर बछड़े की गर्दन सहलाता है | अति-निकट | साँस, घास | — |
| P21 | 1:14–1:19 | सत्यकाम मुड़कर पीछे छूटे आश्रम की ओर देखता है, फिर दृढ़ होकर आगे | निकट, धीमा push-in | "जब तक ये हज़ार नहीं…" | — |
| P22 | 1:19–1:24 | (स्मृति) झोंपड़ी के दीपक में माँ जबाला का चेहरा; वह सच कहती है | निकट, गर्म प्रकाश, हल्का धुँधला किनारा | दीपक की लौ | धीमा dissolve |
| P23 | 1:24–1:29 | दोनों द्वार, विभाजित स्क्रीन: बाएँ आश्रम का बाँस-द्वार खुलता है, दाएँ अभ्यास-भूमि पर द्रोण की पीठ | दोनों स्थिर | एक ही स्वर, दो सप्तक | split |
| P24 | 1:29–1:37 | सत्यकाम की शाम की अग्नि → **मिलान-कट** → एकलव्य की रात की अग्नि | दोनों अति-निकट, लौ एक ही जगह | आग की चटक | match cut |
| P25 | 1:37–1:52 | धीमा pull-out: जंगल के ऊपर रात का आकाश; बहुत दूर दो छोटी आग, दो जंगल | हवाई, धीमा पीछे और ऊपर | संगीत धीरे-धीरे पूरा | — |
| P26 | 1:52–2:00 | शीर्षक (VN/Canva) | — | संगीत का अन्तिम स्वर, फिर मौन | — |

**लय का नियम:** 0:00–0:58 तेज़ (2–4 से. के कट), 1:01–1:52 खुला और धीमा (4–8 से.)। एक तेज़, एक शान्त: यही उतार-चढ़ाव दर्शक को बाँधता है।

---

## 5. Flow के लिए वीडियो-prompts
**कैसे:** पहले पात्र-चित्र बनाइए (नीचे खण्ड 6)। फिर हर शॉट में उसे Ingredient बनाइए (अधिकतम 3)। सभी क्लिप मौन हैं; वाचन ElevenLabs से। P10 और P17 सबसे ज़रूरी हैं, इन्हें 3–4 बार बनाकर सबसे अच्छा चुनिए।

### P01 · आँख खुलती है
**Ingredients:** EKALAVYA v4
```
Extreme close-up shot, static camera, macro lens. EKALAVYA, a lean sixteen-year-old forest youth with dark brown skin smeared with dried grey mud, long matted black hair, intense dark eyes. In near-total darkness his EYE slowly OPENS; the tiny orange reflection of a campfire flickers in the wet surface of the eye. Only the eye and the mud-cracked skin around it are lit, everything else black. Sound: night crickets, one slow breath. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest at night, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, deep forest green, moonlight blue and firelight amber palette. No subtitles, no on-screen text. Avoid: metal, modern objects, any written letters.
```

### P02 · डोरी खिंचती है
**Ingredients:** EKALAVYA v4
```
Extreme close-up shot, slow motion, camera locked beside the face. EKALAVYA, a lean sixteen-year-old forest youth with dark brown skin smeared with dried grey mud, long matted black hair, wearing a black deerskin over a rough bark-fibre waist-cloth. His mud-caked fingers DRAW a twisted plant-fibre bowstring BACK until it presses against his cheek; the bamboo bow CREAKS and bends; a reed arrow with a feather fletch trembles slightly. Cold blue pre-dawn light from the left, faint amber firelight from behind. Sound: the creak of bamboo, a held breath. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, deep forest green, moonlight blue and firelight amber palette. No subtitles, no on-screen text. Avoid: metal arrowheads that shine like steel, modern objects, any written letters.
```

### P03 · मिट्टी के गुरु
**Ingredients:** CLAY-DRONA v4, EKALAVYA v4
```
Wide shot, slow push-in through hanging mist. Under a huge old banyan tree in a misty forest clearing stands a rough life-size clay statue of a seated bearded teacher, hand-shaped from river mud, cracked in places, a few wild flowers and a small clay oil lamp placed at its feet. In the foreground, out of focus, the dark silhouette of EKALAVYA, a lean sixteen-year-old forest youth with long matted hair and a bamboo bow, KNEELS and TOUCHES his forehead to the ground before the statue. Thin shafts of pale dawn light cut through the mist. Sound: dripping leaves, distant birds, a low hum of wind. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, deep forest green, mist grey and pale gold palette. No subtitles, no on-screen text. Avoid: stone idols, painted or decorated statues, temples, modern objects, any written letters.
```

### P04 · बाण छूटता है
**Ingredients:** EKALAVYA v4
```
Medium close-up shot from just behind the right shoulder, then a fast whip-pan following the arrow. EKALAVYA, a lean sixteen-year-old forest youth with dark brown skin smeared with dried grey mud, long matted black hair, wearing a black deerskin over a rough bark-fibre waist-cloth, RELEASES the arrow; the camera WHIP-PANS with it to a thick tree trunk thirty metres away, where it STRIKES dead centre in a tight cluster of dozens of earlier reed arrows already buried in the bark. Morning mist, low golden side light. Sound: a sharp bowstring twang, a thud into wood. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, deep forest green and pale gold palette. No subtitles, no on-screen text. Avoid: painted targets, metal, modern objects, any written letters.
```

### P05 · बरसों का अभ्यास (ज़मीन)
```
High-angle crane shot, camera slowly DESCENDS from the treetops to the ground. A forest clearing at sunrise; the ground around a big tree trunk is littered with hundreds of broken and splintered reed arrows, half buried in dry leaves; a bamboo bow leans against a rock; deep footprints worn into the earth in one spot from standing there day after day. No person in frame. Sun rays through the canopy, floating dust. Sound: birds waking, wind in leaves. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, deep forest green and morning gold palette. No subtitles, no on-screen text. Avoid: metal, modern objects, any written letters.
```

### P06 · राजकुमारों के रथ
**Ingredients:** ARJUNA v4
```
Low-angle shot at wheel height, camera static as chariots RUSH PAST very close to the lens. Light two-wheeled wooden war chariots with spoked wheels, each pulled by two horses, burst OUT of the forest edge onto a dusty track; young princes in unstitched white garments with bows stand in them; in the second chariot ARJUNA, a tall seventeen-year-old Kuru prince with wheat-brown skin, shoulder-length black hair tied with a thin plain gold band, a faint first moustache, white cotton garments with a deep blue border, a leather arm-guard on his left forearm, holds a large bamboo bow. Dust clouds lit by low morning sun. Sound: rattling wooden wheels, hooves, snorting horses. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, dusty ochre and morning gold palette. No subtitles, no on-screen text. Avoid: four-wheeled carts, iron-rimmed modern wheels, saddles, stirrups, flags with writing, any written letters.
```

### P07 · कुत्ता दौड़ता है
```
Ground-level tracking shot, camera RUNS alongside at the height of the dog. A lean brown Indian hunting dog with a rope collar RUNS fast through ferns and dry leaves in a dense forest, nose down, ears back, following a scent. Dappled green-gold light flickers over it. Sound: panting, rustling leaves, snapping twigs. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, deep forest green and gold palette. No subtitles, no on-screen text. Avoid: leather or metal collars, modern breeds, any written letters.
```

### P08 · कुत्ता भौंकता है
```
Medium shot from behind and slightly above the dog. The lean brown Indian hunting dog with a rope collar STOPS in a misty clearing and BARKS furiously at a dark, still shape half hidden among the tree trunks ahead, which stays out of focus. Mist, cold blue shade, a single shaft of sunlight. Sound: loud repeated barking echoing in the forest. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, deep forest green and mist grey palette. No subtitles, no on-screen text. Avoid: metal, modern objects, any written letters.
```

### P09 · आँख बन्द, केवल सुनना
**Ingredients:** EKALAVYA v4
```
Extreme close-up shot, very slow push-in on the face. EKALAVYA, a lean sixteen-year-old forest youth with dark brown skin smeared with dried grey mud, long matted black hair falling across his face. His EYES are CLOSED; he slowly TILTS his head a few degrees toward a sound on his left, listening, perfectly calm; a bead of sweat runs through the dried mud on his temple. Soft green forest shade. Sound: barking from a distance, his slow breathing. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, deep forest green palette. No subtitles, no on-screen text. Avoid: metal, modern objects, any written letters.
```

### P10 · सात बाण एक साथ (सबसे ज़रूरी शॉट)
**Ingredients:** EKALAVYA v4
```
Extreme close-up shot, high-speed slow motion, camera beside the bow hand. EKALAVYA, a lean sixteen-year-old forest youth with dark brown skin smeared with dried grey mud, long matted black hair, eyes still CLOSED. Between his mud-caked fingers he holds SEVEN thin reed arrows fanned together on the bamboo bow; he RELEASES them all at once and the seven arrows LEAP forward together, feathers spinning, flying AWAY from the camera into the misty forest. Shafts of cold light. Sound: a single deep twang and the hiss of seven arrows cutting the air. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, deep forest green and cold silver palette. No subtitles, no on-screen text. No animal visible, no blood, no injury shown. Avoid: metal, modern objects, any written letters.
```

### P11 · अचानक सन्नाटा
```
Wide shot, completely static camera. An empty forest path covered with fallen leaves, mist hanging between tall sal trees; nothing moves except a few leaves slowly FALLING through a shaft of light. Sound: total silence, then one distant bird. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, deep forest green and mist grey palette. No subtitles, no on-screen text. No animal visible, no blood. Avoid: modern objects, any written letters.
```

### P12 · दंग राजकुमार
**Ingredients:** ARJUNA v4
```
Medium shot, slow lateral dolly along a line of faces. Five young Kuru princes in unstitched white garments, bows in hand, stand frozen at the edge of a clearing, STARING down at something just below the frame in disbelief; among them ARJUNA, a tall seventeen-year-old prince with wheat-brown skin, shoulder-length black hair tied with a thin plain gold band, a faint first moustache, white garments with a deep blue border, a leather arm-guard on his left forearm, whose expression turns from amazement to quiet unease. Soft overcast forest light. Sound: wind, a nervous horse snorting behind them. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, forest green and soft white palette. No subtitles, no on-screen text. No animal and no injury visible in frame. Avoid: metal armour, crowns, modern objects, any written letters.
```

### P13 · अर्जुन मुड़ता है
**Ingredients:** ARJUNA v4
```
Close-up shot, static camera. ARJUNA, a tall seventeen-year-old Kuru prince with wheat-brown skin, shoulder-length black hair tied with a thin plain gold band, a faint first moustache, white garments with a deep blue border, his face half in deep shadow. He LOWERS his eyes, his jaw tightens, and he slowly TURNS AWAY out of the frame, leaving only blurred forest behind. Hard side light. Sound: wind, distant birds. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, forest green and shadow palette. No subtitles, no on-screen text. Avoid: metal armour, crowns, modern objects, any written letters.
```

### P14 · एकान्त में शिकायत
**Ingredients:** ARJUNA v4, DRONA v4
```
Medium shot through a half-open wooden door, camera slowly creeps closer. Inside a dim mud-walled room lit by a single clay oil lamp, ARJUNA, a tall seventeen-year-old prince with shoulder-length black hair tied with a thin plain gold band, white garments with a deep blue border, seen from behind, speaks quietly to DRONA, a stern Indian teacher of archery about fifty-five with a grey-streaked black beard, hair in a topknot, a muscular frame, an unstitched white lower cloth and white shawl, a sacred thread across his chest; DRONA LISTENS without moving, his face lit from below by the lamp, then slowly LOOKS UP. Sound: a flickering flame, muffled indistinct whispers too soft to understand. Epic historical feature-film look, ancient India, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, deep shadow and lamp amber palette. All spoken words strictly in Hindi only, never English. Ambient sound, no background music. No subtitles, no on-screen text. Avoid: metal furniture, glass, modern objects, any written letters.
```

### P15 · गुरु के पैर जंगल की ओर
**Ingredients:** DRONA v4
```
Low tracking shot at ankle height, camera moves backward in front of the feet. The bare feet of DRONA, a stern Indian archery teacher with the hem of an unstitched white lower cloth, WALK steadily over dry leaves and roots into a dark forest; behind him, out of focus, the bare feet and blue-bordered hem of a young prince follow. Late afternoon light in long slanting beams. Sound: crunching leaves, steady footsteps. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, forest green and late-gold palette. No subtitles, no on-screen text. Avoid: sandals with metal, modern objects, any written letters.
```

### P16 · एकलव्य गुरु को देखता है
**Ingredients:** EKALAVYA v4, DRONA v4
```
Over-the-shoulder shot from behind EKALAVYA, rack focus from him to the distance. EKALAVYA, a lean sixteen-year-old forest youth with dark brown skin smeared with dried grey mud, long matted black hair, wearing a black deerskin over a rough bark-fibre waist-cloth, bow drawn; far away between the trees the white-clad figure of DRONA, a stern Indian teacher about fifty-five with a grey-streaked beard and topknot, APPEARS walking toward him. EKALAVYA slowly LOWERS the bow; the focus SHIFTS from his shoulder to Drona. Golden late light through the trees. Sound: wind dropping, footsteps approaching. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, forest green and late-gold palette. No subtitles, no on-screen text. Avoid: metal, modern objects, any written letters.
```

### P17 · मिट्टी का चेहरा → असली चेहरा (दो क्लिप, मिलान-कट)
**P17a — Ingredients:** CLAY-DRONA v4
```
Extreme close-up shot, very slow push-in, face centred in frame. The face of a rough hand-made clay statue of a bearded teacher, cracked river mud, a few drops of dew running down the cheek like tears, eyes looking straight into the lens. Pale golden light from the left. Sound: a single drip of water. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, earth brown and pale gold palette. No subtitles, no on-screen text. Avoid: painted or decorated statues, stone, any written letters.
```
**P17b — Ingredients:** DRONA v4
```
Extreme close-up shot, very slow push-in, face centred in frame exactly like the previous shot. DRONA, a stern Indian teacher of archery about fifty-five with a grey-streaked black beard, hair in a topknot, deep-set eyes, looking straight into the lens with an unreadable, heavy expression; he BLINKS once, slowly. Pale golden light from the left. Sound: forest silence. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, earth brown and pale gold palette. No subtitles, no on-screen text. Avoid: crowns, metal jewellery, any written letters.
```

### P18 · चार सौ दुबली गायें
```
Extreme wide aerial shot, slow drone glide forward and down. A vast open grassland at the edge of a forest at sunrise; a large herd of about four hundred thin, weak, bony Indian cows with humps walks slowly through tall dry grass, raising golden dust; one small boy walks behind them. Long shadows, mist in the low ground. Sound: soft lowing, hooves in dry grass, wind. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, late Vedic north India, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, dust gold, pale green and soft dawn palette. No subtitles, no on-screen text. Avoid: bells, fences, roads, villages, modern objects, any written letters.
```

### P19 · सत्यकाम गायों के पीछे
**Ingredients:** SATYAKAMA v4
```
Medium tracking shot from behind, camera follows at walking pace. SATYAKAMA, a thin twelve-year-old Indian boy with warm wheat-brown skin, short uncombed black hair, large earnest dark eyes, wearing only a plain undyed coarse cotton waist-cloth, bare chest, bare feet, a thin wooden herding stick in his hand, WALKS steadily behind a slow line of thin humped cows through tall golden grass, gently tapping the ground with the stick. Backlit morning sun, dust glowing around him. Sound: hooves, soft lowing, grass brushing his legs. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, late Vedic north India, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, dust gold and pale green palette. No subtitles, no on-screen text. Avoid: bells, sandals, stitched clothes, modern objects, any written letters.
```

### P20 · कमज़ोर बछड़ा
**Ingredients:** SATYAKAMA v4
```
Extreme close-up shot, static camera, macro lens. The small thin hand of SATYAKAMA, a twelve-year-old Indian boy with warm wheat-brown skin, slowly STROKES the bony neck of a weak young calf; the calf turns its head and NUZZLES his wrist. Soft warm morning light, dust particles in the air. Sound: the calf's breath, wind in the grass. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, late Vedic north India, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, dust gold palette. No subtitles, no on-screen text. Avoid: bells, ropes with metal, modern objects, any written letters.
```

### P21 · पीछे मुड़कर, फिर आगे
**Ingredients:** SATYAKAMA v4
```
Close-up shot, slow push-in on the face. SATYAKAMA, a thin twelve-year-old Indian boy with warm wheat-brown skin, short uncombed black hair, large earnest dark eyes, bare chest, STOPS among the grazing cows and LOOKS BACK over his shoulder toward the far-away forest where thin smoke rises from a hermitage; his lips press together, then he TURNS his face forward again with quiet determination. Wind moves his hair. Late morning light. Sound: wind, distant lowing. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, late Vedic north India, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, dust gold and pale green palette. No subtitles, no on-screen text. Avoid: modern objects, any written letters.
```

### P22 · माँ जबाला (स्मृति)
**Ingredients:** JABALA (v2/v3 वाला पात्र-चित्र), SATYAKAMA v4
```
Close-up shot, slow drifting camera, soft dream-like edges. Inside a small mud hut at night lit by one clay oil lamp, JABALA, an Indian woman about thirty with a tired but dignified face, dark hair loosely tied, wearing a plain unstitched faded cotton sari-like wrap, kneels and HOLDS the face of young SATYAKAMA, a thin twelve-year-old boy, in both hands, looking into his eyes and speaking softly with honest sorrow, lips barely moving. Warm flickering lamp light, deep shadows. Sound: a crackling lamp flame, crickets outside. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, late Vedic north India, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, lamp amber and deep brown palette. No subtitles, no on-screen text. Avoid: stitched blouses, jewellery with gems, metal pots, modern objects, any written letters.
```

### P23 · दो द्वार (विभाजित स्क्रीन — दो क्लिप)
**P23a:** v3 का S02 (सत्यकाम बाँस-द्वार पर) फिर से प्रयोग करें।
**P23b:** v3 का S08 (द्रोण का मुड़ जाना) फिर से प्रयोग करें, पर EKALAVYA का वर्णन नीचे वाले v4 पात्र-चित्र से बदल दें।

### P24 · दो अग्नियाँ (मिलान-कट — दो क्लिप)
**P24a — Ingredients:** SATYAKAMA v4
```
Extreme close-up shot, static camera, the flame centred in frame. At dusk in an open grassland, a small evening fire of dry sticks just catches; the thin hand of SATYAKAMA, a twelve-year-old Indian boy with warm wheat-brown skin, PLACES one more stick on it; behind, out of focus, the dark shapes of resting cows. Sound: crackling fire, a cow settling down. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, late Vedic north India, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, deep blue dusk and fire amber palette. No subtitles, no on-screen text. Avoid: metal, modern objects, any written letters.
```
**P24b — Ingredients:** EKALAVYA v4
```
Extreme close-up shot, static camera, the flame centred in frame exactly like the previous shot. At night deep in a forest, a small fire of dry sticks burns; the mud-caked hand of EKALAVYA, a lean sixteen-year-old forest youth with dark brown skin, PLACES a reed arrow shaft near the fire to straighten it in the heat; behind, out of focus, the pale shape of a clay statue under a tree. Sound: crackling fire, night insects. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India forest, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, deep forest green and fire amber palette. No subtitles, no on-screen text. Avoid: metal, modern objects, any written letters.
```

### P25 · दो जंगल, दो आग
```
Extreme wide aerial shot, camera slowly PULLS BACK and RISES into the night sky. Below, an endless dark forest and open grassland under a sky full of stars and a thin moon; two tiny orange campfires glow far apart from each other, one in the open grassland and one deep inside the forest, separated by a winding silver river. Sound: night wind, faint crickets. No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music. Epic historical feature-film look, ancient India at night, photorealistic, anamorphic widescreen, subtle film grain, deep night blue, silver and two small points of amber. No subtitles, no on-screen text. Avoid: city lights, roads, modern objects, any written letters.
```

---

## 6. नए पात्र-चित्र (v4) — पहले ये बनाइए
### EKALAVYA v4 (ग्रन्थ के अनुसार: म.भा. 1.123.18, 30)
```
Full-body character reference, standing, neutral pose, front view. EKALAVYA, a lean sixteen-year-old forest youth with dark brown skin smeared with dried grey mud, long matted black hair falling past his shoulders, intense dark eyes, wearing a black deerskin over a rough bark-fibre waist-cloth, a bamboo bow in his left hand, a quiver of reed arrows on his back, barefoot. Plain neutral grey studio background, soft even light. Epic historical feature-film look, ancient India, photorealistic, subtle film grain. No subtitles, no on-screen text. Avoid: metal, jewellery, stitched clothes, any written letters.
```
### CLAY-DRONA v4 (म.भा. 1.123.12: "द्रोणं महीमयम्")
```
Full-body reference of a statue, front view. A rough life-size clay statue of a seated bearded teacher with a topknot, hand-shaped from grey-brown river mud by an untrained but devoted hand, finger marks visible, cracked in places, unpainted, no ornaments. Plain neutral grey studio background, soft even light. Photorealistic, subtle film grain. No subtitles, no on-screen text. Avoid: stone, paint, gold, temple style, any written letters.
```
### SATYAKAMA v4, DRONA v4, ARJUNA v4
ये v3 वाले पात्र-चित्र ही हैं (`04_SCENES/Visual_Continuity.md`), इन्हें बदलने की ज़रूरत नहीं।

---

## 7. VN में जोड़ने के नियम (असली मज़ा यहीं आता है)
1. **वाचन को ढीला न छोड़ें:** हर पंक्ति के बाद 0.3–0.6 से. का ठहराव। "गुरु-दक्षिणा माँगने" के बाद पूरा 1 से. काला।
2. **J-cut:** अगले शॉट की आवाज़ (टंकार, भौंकना) पिछले दृश्य के अन्त से 0.5 से. पहले शुरू करें।
3. **ध्वनि वाचन जितनी ही ज़रूरी:** P04, P10 की टंकार और P11 का पूर्ण मौन, ये तीन क्षण पूरी शुरुआत को पकड़ते हैं।
4. **संगीत दो रंग का:** एकलव्य वाला भाग गहरा, धीमी ताल (ड्रोन + ढोल की धीमी थाप); सत्यकाम वाला भाग खुला (बाँसुरी/सारंगी)। P17 के बाद एकदम रुकें।
5. **रंग:** एकलव्य वाले शॉट हरे-नीले और ठण्डे; सत्यकाम वाले सुनहरे और गर्म। दोनों P24 की अग्नि पर मिलते हैं।
6. **हर AI-शॉट पर** कोने में छोटा "कलात्मक पुनर्निर्माण", पहली बार 6 से. तक, फिर हर नए भाग की शुरुआत में।
7. **हिंसा नहीं:** कुत्ता बाण लगने के बाद कभी फ़्रेम में नहीं आता; केवल मौन और चेहरों की प्रतिक्रिया।

---

## 8. शीर्षक और thumbnail (CTR के लिए) — सुझाव, स्वीकृति हेतु
| # | शीर्षक | Thumbnail |
|---|---|---|
| 1 | **गुरु ने अँगूठा क्यों माँगा? एकलव्य और सत्यकाम: महाभारत और उपनिषद् की असली कहानी** | बाएँ: मिट्टी सना एकलव्य का चेहरा, आँखों में आग का प्रतिबिम्ब; दाएँ पीछे: धुंध में मिट्टी के गुरु। केवल 2 शब्द: "गुरु-दक्षिणा?" |
| 2 | **जिस बालक का गोत्र उसकी माँ भी नहीं जानती थी, वह ऋषि कैसे बना?** | सत्यकाम का चेहरा, पीछे सैकड़ों दुबली गायें सुनहरी धूल में। 2 शब्द: "गोत्र क्या है?" |
| 3 | **जन्म या कर्म? गुरुकुल के द्वार पर दो बालक** (वर्तमान शीर्षक) | दोनों चेहरे, बीच में बाँस का द्वार |

**मेरी राय:** पहला शीर्षक। जिज्ञासा सबसे तीखी है और दावा पूरी तरह ग्रन्थ के भीतर है (1.123.35)। Thumbnail में 3 से अधिक शब्द नहीं; मोबाइल पर चेहरा बड़ा हो।

---

## 9. आगे का क्रम
1. आप यह 2 मिनट Flow और VN में बनाकर देखें। अनुमान: 25–28 क्लिप, जिनमें P10 और P17 कई बार बनेंगे।
2. यदि यह आपको बाँध ले, तो मैं पूरी फ़िल्म (12–13 मिनट) इसी ढंग से, ऊपर के "दो बालक, दो जंगल" ढाँचे पर लिखूँगा।
3. यदि कहीं कमज़ोर लगे, तो बताइए कौन-सा शॉट या कौन-सा पल। वहीं से सुधार होगा।
