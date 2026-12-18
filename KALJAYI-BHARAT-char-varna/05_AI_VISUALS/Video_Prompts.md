# Google Flow वीडियो Prompts

**सेटिंग:** 16:9 · Veo 3.1 · जाँच हेतु Fast, अन्तिम हेतु पूर्ण गुणवत्ता · हर शॉट के 2–4 संस्करण
**क्रम:** पहले केवल हुक के 5 शॉट बनाकर जाँचें (पात्र, आवाज़, भाषा, दिशा)।

---

**शॉट S01 · _[छोटा शीर्षक]_**
फ़ोटो लगाएँ: **[पात्र]** + **[स्थान]**  _(या: कोई नहीं — केवल prompt डालें)_
```
[Shot type], [camera movement]. [Full character description repeated]. [Action with CAPITAL direction words: ENTERS, TOWARD the camera]. [Dialogue: He says in Hindi with ..., lips in sync: "…" — OR narrator line — OR nothing]. Sound: [ambient sounds]. Epic historical feature-film look, ancient India, photorealistic, anamorphic widescreen, shallow depth of field, subtle film grain, warm gold and deep red palette. [LANGUAGE LINE] No subtitles, no on-screen text.
```
भाषा-पंक्ति —
- संवाद/वाचक: `All spoken words strictly in Hindi only, never English. Ambient sound, no background music.`
- मौन: `No speech, no voice, no narration, no words at all in this shot; only ambient sound, no background music.`

## समस्या-निवारण
| समस्या | उपाय |
|---|---|
| दिशा उलटी | Frames to Video में सही start frame |
| अंग्रेज़ी आवाज़ | 2–3 बार दोबारा; फिर VN में mute + ElevenLabs |
| चेहरा बदला | वर्णन दोहराएँ, Ingredients कम करें |
| आवाज़ सपाट | ElevenLabs की गहरी आवाज़ से बदलें |
