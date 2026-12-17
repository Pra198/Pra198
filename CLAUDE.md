# इस भण्डार के लिए निर्देश

## रचनानुवादकौमुदी पाठ-वीडियो (संस्कृत दर्शन)
जब भी उपयोगकर्ता रचनानुवादकौमुदी (डॉ० कपिलदेव द्विवेदी) के किसी अभ्यास का वीडियो, पटकथा, बोर्ड वाला पाठ, अगला अभ्यास, या ElevenLabs की आवाज़ से वीडियो माँगे:

1. सबसे पहले `rachananuvad-video/SKILL.md` पूरा पढ़ें और उसी के चरणों का ठीक-ठीक पालन करें। यह वही skill है जो उपयोगकर्ता के खाते में "rachananuvad-video" नाम से है; यदि खाते वाली skill और यह प्रति अलग हों, तो उपयोगकर्ता से पूछें कि कौन-सी मानें।
2. script यहाँ से चलाएँ: `python3 rachananuvad-video/scripts/make_lesson.py check|script|stills|render …`
   (ज़रूरी: numpy, opencv-python-headless, pillow, cairocffi, ffmpeg — न हों तो `pip install --break-system-packages opencv-python-headless cairocffi`)।
3. हर अभ्यास की पाठ-फ़ाइल `rachananuvad-video/lessons/abhyas-NN.json` में रखें। उपयोगकर्ता की स्वीकृति मिलने पर उसका `status` बदलें और उपयोगकर्ता की अनुमति से commit/push करें, ताकि अगला सत्र वहीं से आगे बढ़े।
4. बने वीडियो का रूप `rachananuvad-video/references/approved-abhyas-01/` के चित्रों से मिलाएँ।
5. पुस्तक की स्कैन PDF भण्डार में नहीं है — हर नए सत्र में उपयोगकर्ता से अपलोड करवाएँ।

उपयोगकर्ता से सारी बात सरल हिन्दी में, बिना तकनीकी शब्दों के करें।

## अभ्यासों की स्थिति
- अभ्यास १ — स्वीकृत, वीडियो बन चुका (`lessons/abhyas-01.json`)।
- अभ्यास २ — पटकथा स्वीकृत (`lessons/abhyas-02.json`); ElevenLabs पाठ दिया जा चुका, उपयोगकर्ता की mp3 की प्रतीक्षा। `notes` की ⚠ बातें छपी पुस्तक से मिलवानी हैं।
