import streamlit as st
import random
import requests

# पेज सेटअप
st.set_page_config(page_title="NDA Genius Cadet v2 - Class 9", page_icon="🎖️", layout="centered")

st.title("🎖️ NDA Genius Cadet (v2)")
st.caption("Class 9 Foundation | Brain Gym • NDA Quiz • Puzzles • AI Mentor")

# साइडबार: फ्री AI Mentor के लिए Gemini API Key
with st.sidebar:
    st.header("🤖 AI Mentor सेटिंग्स")
    gemini_key = st.text_input("Free Gemini API Key डालें:", type="password", placeholder="AIzaSy...")
    st.caption("फ्री Key बनाने के लिए aistudio.google.com पर जाएं। बिना Key के भी बाकी सारे टैब 100% फ्री चलेंगे।")

# Session State सेटअप
if "math_score" not in st.session_state:
    st.session_state.math_score = 0
if "math_streak" not in st.session_state:
    st.session_state.math_streak = 0
if "math_q" not in st.session_state:
    st.session_state.math_q = None
if "math_ans" not in st.session_state:
    st.session_state.math_ans = None
if "math_feedback" not in st.session_state:
    st.session_state.math_feedback = ""

def new_math_question(level):
    if level == "Easy (Warm-up)":
        a, b = random.randint(12, 50), random.randint(11, 40)
        op = random.choice(["+", "-"])
        q = f"{a} {op} {b}"
        ans = a + b if op == "+" else a - b
    elif level == "Medium (Speed)":
        op = random.choice(["×", "²"])
        if op == "×":
            a, b = random.randint(11, 25), random.randint(6, 15)
            q = f"{a} × {b}"
            ans = a * b
        else:
            a = random.randint(11, 30)
            q = f"{a}² (Square of {a})"
            ans = a * a
    else:
        a = random.choice([10, 20, 25, 50, 75])
        b = random.choice([40, 80, 120, 200, 360, 400])
        q = f"{a}% of {b}"
        ans = int((a / 100) * b)
    st.session_state.math_q = q
    st.session_state.math_ans = ans

# 6 मुख्य टैब
tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "⚡ Maths", "🎯 Quiz", "🧩 Puzzles", "🎖️ SSB", "🤖 AI Teacher", "🏃‍♂️ Rank"
])

# ==========================================
# TAB 1: MENTAL MATHS GYM
# ==========================================
with tab1:
    st.subheader("⚡ दिमाग की स्पीड बढ़ाएं (बिना पेन-पेपर के)")
    c1, c2 = st.columns(2)
    c1.metric("🏆 Score", st.session_state.math_score)
    c2.metric("🔥 Streak", st.session_state.math_streak)

    level = st.selectbox("लेवल चुनें:", ["Easy (Warm-up)", "Medium (Speed)", "Hard (NDA Percentage)"])
    if st.session_state.math_q is None:
        new_math_question(level)

    st.info(f"### सवाल:  `{st.session_state.math_q} = ?`")
    user_ans = st.text_input("अपना जवाब लिखें (सिर्फ नंबर):", key="math_input")

    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("✅ चेक करें", use_container_width=True):
            try:
                if int(user_ans.strip()) == st.session_state.math_ans:
                    st.session_state.math_score += 10
                    st.session_state.math_streak += 1
                    st.session_state.math_feedback = "success"
                    new_math_question(level)
                    st.rerun()
                else:
                    st.session_state.math_streak = 0
                    st.error(f"❌ गलत! सही जवाब था: **{st.session_state.math_ans}**")
            except ValueError:
                st.warning("कृपया सिर्फ सही नंबर लिखें।")
    with col_b:
        if st.button("🔄 नया सवाल", use_container_width=True):
            st.session_state.math_feedback = ""
            new_math_question(level)
            st.rerun()

    if st.session_state.math_feedback == "success":
        st.success("🎉 शाबाश! बिल्कुल सही जवाब (+10 पॉइंट्स)। अगला सवाल ऊपर है!")

# ==========================================
# TAB 2: CLASS 9 + NDA FOUNDATION QUIZ (20+ सवाल)
# ==========================================
with tab2:
    st.subheader("🎯 Class 9 + NDA Foundation Quiz")

    all_quiz = [
        {"sub": "Science", "q": "न्यूटन के किस नियम को 'जड़त्व का नियम' (Law of Inertia) कहा जाता है?", "opt": ["पहला नियम", "दूसरा नियम", "तीसरा नियम", "गुरुत्वाकर्षण नियम"], "ans": "पहला नियम", "exp": "पहला नियम कहता है कि कोई वस्तु तब तक स्थिर या गति में रहती है जब तक बाहरी बल न लगे।"},
        {"sub": "Science", "q": "शुद्ध जल (Pure Water) का pH मान कितना होता है?", "opt": ["5", "7", "9", "14"], "ans": "7", "exp": "7 उदासीन (Neutral) होता है। 7 से कम अम्लीय और 7 से ज़्यादा क्षारीय होता है।"},
        {"sub": "Science", "q": "कोशिका का 'पावरहाउस' (Powerhouse of the Cell) किसे कहते हैं?", "opt": ["केंद्रक (Nucleus)", "माइटोकॉन्ड्रिया (Mitochondria)", "राइबोसोम", "लाइसोसोम"], "ans": "माइटोकॉन्ड्रिया (Mitochondria)", "exp": "माइटोकॉन्ड्रिया ATP के रूप में कोशिका के लिए ऊर्जा बनाता है।"},
        {"sub": "Science", "q": "बल (Force) का SI मात्रक क्या है?", "opt": ["जूल (Joule)", "वाट (Watt)", "न्यूटन (Newton)", "पास्कल (Pascal)"], "ans": "न्यूटन (Newton)", "exp": "बल = द्रव्यमान × त्वरण (F = ma), और इसका SI मात्रक न्यूटन (N) है।"},
        {"sub": "Science", "q": "ध्वनि (Sound) सबसे तेज़ किस माध्यम में चलती है?", "opt": ["हवा (Gas)", "पानी (Liquid)", "लोहा/ठोस (Solid)", "निर्वात (Vacuum)"], "ans": "लोहा/ठोस (Solid)", "exp": "ठोस में अणु बहुत पास-पास होते हैं, इसलिए ध्वनि सबसे तेज़ चलती है। निर्वात में ध्वनि नहीं चल सकती।"},
        {"sub": "Maths", "q": "यदि किसी त्रिभुज के दो कोण 55° और 65° हैं, तो तीसरा कोण कितना होगा?", "opt": ["50°", "60°", "70°", "80°"], "ans": "60°", "exp": "त्रिभुज के तीनों कोणों का योग 180° होता है। 180 - (55+65) = 60°।"},
        {"sub": "Maths", "q": "सबसे छोटी अभाज्य संख्या (Smallest Prime Number) कौन-सी है?", "opt": ["0", "1", "2", "3"], "ans": "2", "exp": "2 सबसे छोटी और एकमात्र सम (Even) अभाज्य संख्या है।"},
        {"sub": "Maths", "q": "√2 कैसी संख्या है?", "opt": ["परिमेय (Rational)", "अपरिमेय (Irrational)", "पूर्णांक (Integer)", "प्राकृत (Natural)"], "ans": "अपरिमेय (Irrational)", "exp": "√2 को p/q के रूप में नहीं लिखा जा सकता, इसलिए यह अपरिमेय संख्या है (Class 9 Ch-1)।"},
        {"sub": "Maths", "q": "यदि x + 1/x = 5 हो, तो x² + 1/x² का मान क्या होगा?", "opt": ["25", "23", "27", "20"], "ans": "23", "exp": "(x + 1/x)² = x² + 1/x² + 2 => 25 - 2 = 23। यह NDA का फेवरेट शॉर्टकट है!"},
        {"sub": "Maths", "q": "एक वृत्त (Circle) की सबसे बड़ी जीवा (Longest Chord) क्या कहलाती है?", "opt": ["त्रिज्या (Radius)", "व्यास (Diameter)", "चाप (Arc)", "स्पर्श रेखा"], "ans": "व्यास (Diameter)", "exp": "केंद्र से होकर जाने वाली जीवा सबसे बड़ी होती है, जिसे व्यास (Diameter) कहते हैं।"},
        {"sub": "English", "q": "'COURAGEOUS' शब्द का सही Synonym (पर्यायवाची) क्या है?", "opt": ["Timid", "Brave", "Lazy", "Weak"], "ans": "Brave", "exp": "Courageous का मतलब 'साहसी' होता है, जो Brave का समानार्थी है।"},
        {"sub": "English", "q": "'ANCIENT' (प्राचीन) का सही Antonym (विलोम) क्या है?", "opt": ["Old", "Modern", "Historic", "Past"], "ans": "Modern", "exp": "Ancient का मतलब पुराना होता है और Modern का मतलब आधुनिक (नया)।"},
        {"sub": "English", "q": "सही वाक्य चुनें: He ___ to school every day.", "opt": ["go", "goes", "going", "gone"], "ans": "goes", "exp": "Simple Present Tense में He/She/It (Singular) के साथ verb में s/es लगता है।"},
        {"sub": "English", "q": "'VIGILANT' (सतर्क) का सही Synonym क्या है?", "opt": ["Careless", "Alert", "Sleepy", "Blind"], "ans": "Alert", "exp": "Vigilant का मतलब सावधान या सतर्क (Alert) होता है—यह NDA English में बार-बार आता है।"},
        {"sub": "GK", "q": "National Defence Academy (NDA) कहाँ स्थित है?", "opt": ["देहरादून", "खड़कवासला (पुणे)", "नई दिल्ली", "जोधपुर"], "ans": "खड़कवासला (पुणे)", "exp": "NDA पुणे के खड़कवासला में है, जहाँ थल, जल और वायु सेना के कैडेट्स की ट्रेनिंग होती है।"},
        {"sub": "GK", "q": "हल्दीघाटी का युद्ध (1576) महाराणा प्रताप और किसकी सेना के बीच हुआ था?", "opt": ["बाबर", "अकबर", "औरंगज़ेब", "शेरशाह सूरी"], "ans": "अकबर", "exp": "18 जून 1576 को महाराणा प्रताप और अकबर की सेना के बीच हल्दीघाटी का युद्ध हुआ था।"},
        {"sub": "GK", "q": "भारतीय सेना दिवस (Indian Army Day) हर साल कब मनाया जाता है?", "opt": ["15 जनवरी", "26 जनवरी", "4 दिसंबर", "8 अक्टूबर"], "ans": "15 जनवरी", "exp": "15 जनवरी 1949 को फील्ड मार्शल के. एम. करियप्पा भारतीय सेना के पहले भारतीय कमांडर बने थे।"},
        {"sub": "GK", "q": "भारत का संविधान कब लागू हुआ था?", "opt": ["15 अगस्त 1947", "26 नवंबर 1949", "26 जनवरी 1950", "2 अक्टूबर 1950"], "ans": "26 जनवरी 1950", "exp": "26 नवंबर 1949 को संविधान बनकर तैयार हुआ और 26 जनवरी 1950 को पूरे देश में लागू हुआ।"},
    ]

    sub_filter = st.selectbox("विषय चुनें:", ["All", "Maths", "Science", "English", "GK"])
    filtered_quiz = all_quiz if sub_filter == "All" else [q for q in all_quiz if q["sub"] == sub_filter]

    if "q_idx" not in st.session_state or st.session_state.q_idx >= len(filtered_quiz):
        st.session_state.q_idx = 0

    item = filtered_quiz[st.session_state.q_idx]
    st.markdown(f"**विषय:** `{item['sub']}` | **सवाल {st.session_state.q_idx + 1} / {len(filtered_quiz)}**")
    st.write(f"#### {item['q']}")

    choice = st.radio("विकल्प चुनें:", item["opt"], key=f"radio_{sub_filter}_{st.session_state.q_idx}")

    cq1, cq2 = st.columns(2)
    with cq1:
        if st.button("जवाब लॉक करें 🔒", use_container_width=True):
            if choice == item["ans"]:
                st.success(f"✅ बिल्कुल सही!\n\n**क्यों?** {item['exp']}")
            else:
                st.error(f"❌ गलत। सही उत्तर: **{item['ans']}**\n\n**क्यों?** {item['exp']}")
    with cq2:
        if st.button("अगला सवाल ➡️", use_container_width=True):
            st.session_state.q_idx = (st.session_state.q_idx + 1) % len(filtered_quiz)
            st.rerun()

# ==========================================
# TAB 3: BRAIN PUZZLES (LOGICAL REASONING)
# ==========================================
with tab3:
    st.subheader("🧩 जीनियस ब्रेन पज़ल (Logic & IQ)")
    puzzles = [
        {"p": "सीरीज़ पूरी करें: 2, 6, 12, 20, 30, ?", "a": "42", "h": "अंतर देखें: +4, +6, +8, +10, तो अगला +12 होगा (30 + 12 = 42)।"},
        {"p": "अगर 3 बिल्लियाँ 3 मिनट में 3 चूहे पकड़ती हैं, तो 100 बिल्लियाँ 100 चूहे पकड़ने में कितने मिनट लेंगी?", "a": "3 मिनट", "h": "हर 1 बिल्ली को 1 चूहा पकड़ने में 3 मिनट लगते हैं, इसलिए 100 बिल्लियाँ एक साथ 3 मिनट में 100 चूहे पकड़ लेंगी!"},
        {"p": "एक दौड़ में आपने दूसरे नंबर पर दौड़ रहे खिलाड़ी को पीछे छोड़ दिया। अब आप किस नंबर पर हैं?", "a": "दूसरे (2nd)", "h": "आपने 2nd वाले को पीछे छोड़ा है, तो आप उसकी जगह यानी 2nd नंबर पर आ गए (1st पर नहीं)!"},
        {"p": "सीरीज़ पूरी करें: 1, 4, 9, 16, 25, ?", "a": "36", "h": "ये सभी संख्याओं के वर्ग (Squares) हैं: 1², 2², 3², 4², 5², तो अगला 6² = 36 होगा।"},
        {"p": "अगर CAT = 24 है (C=3, A=1, T=20), तो DOG = ?", "a": "26", "h": "D=4, O=15, G=7 => 4 + 15 + 7 = 26। (NDA में ऐसे कोडिंग सवाल आते हैं!)"}
    ]
    p_idx = st.selectbox("पज़ल चुनें:", range(len(puzzles)), format_func=lambda i: f"Puzzle #{i+1}")
    st.warning(f"### 🤔 {puzzles[p_idx]['p']}")
    st.text_input("अपना जवाब सोचकर यहाँ लिखें:", key=f"puz_in_{p_idx}")
    if st.button("सही जवाब और लॉजिक देखें 💡", key=f"puz_btn_{p_idx}"):
        st.success(f"**सही जवाब:** {puzzles[p_idx]['a']}\n\n**लॉजिक:** {puzzles[p_idx]['h']}")

# ==========================================
# TAB 4: SSB OFFICER MINDSET
# ==========================================
with tab4:
    st.subheader("🎖️ SSB Officer Mindset")
    wat_words = {
        "FAILURE (असफलता)": "Failure teaches valuable lessons that lead to future success.",
        "DISCIPLINE (अनुशासन)": "Discipline turns daily small efforts into extraordinary achievements.",
        "TEAM (टीम)": "A united team overcomes the toughest challenges easily.",
        "RISK (जोखिम)": "Calculated risk with proper planning brings great success.",
        "LEADER (नेता)": "A true leader inspires others by setting an example."
    }
    w = st.selectbox("WAT शब्द चुनें:", list(wat_words.keys()))
    st.text_input(f"'{w}' पर एक पॉजिटिव वाक्य लिखें:")
    if st.button("ऑफिसर उदाहरण देखें 💡", key="wat_b"):
        st.info(f"**Officer Example:** {wat_words[w]}")

    st.divider()
    srt_list = [
        {"sit": "स्कूल जाते समय एक बुज़ुर्ग का सामान गिर गया और उन्हें चोट लग गई। एग्जाम में 20 मिनट बाकी हैं। क्या करेंगे?", "ideal": "तुरंत रुककर उन्हें सुरक्षित किनारे बैठाएंगे, पास के व्यक्ति से मदद सुनिश्चित करेंगे, और तेज़ी से स्कूल पहुँचकर एग्जाम देंगे।"},
        {"sit": "आपकी क्लास का दोस्त एग्जाम में नकल के लिए मदद मांगता है। क्या करेंगे?", "ideal": "साफ और विनम्रता से मना कर देंगे। एग्जाम के बाद उसे खुद कठिन टॉपिक्स की तैयारी करवाएंगे।"}
    ]
    s_i = st.radio("SRT सिचुएशन:", [0, 1], format_func=lambda x: f"Situation {x+1}")
    st.warning(srt_list[s_i]["sit"])
    st.text_area("आपका फैसला लिखें:")
    if st.button("सही ऑफिसर एक्शन देखें 🎖️", key="srt_b"):
        st.success(f"**Ideal Action:** {srt_list[s_i]['ideal']}")

# ==========================================
# TAB 5: FREE AI NDA MENTOR (GEMINI)
# ==========================================
with tab5:
    st.subheader("🤖 AI NDA Mentor (कुछ भी पूछें)")
    st.caption("Class 9 Maths, Science, English या NDA से जुड़ा कोई भी डाउट पूछें।")

    doubt = st.text_area("अपना सवाल लिखें:", placeholder="उदाहरण: न्यूटन का दूसरा नियम आसान भाषा में समझाओ, या NDA की तैयारी कैसे करूँ?")
    if st.button("AI टीचर से पूछें 🚀", use_container_width=True):
        if not gemini_key:
            st.warning("⚠️ कृपया ऊपर बाईं ओर `>>` दबाकर साइडबार में अपनी फ्री **Gemini API Key** डालें।")
        elif not doubt.strip():
            st.warning("कृपया पहले अपना सवाल लिखें।")
        else:
            with st.spinner("AI टीचर जवाब तैयार कर रहे हैं..."):
                url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={gemini_key}"
                prompt = (
                    "तुम एक शानदार भारतीय शिक्षक और NDA Mentor हो। "
                    "एक 9वीं क्लास के छात्र को नीचे दिए गए सवाल का जवाब बहुत आसान हिंदी/हिंग्लिश में, "
                    "उदाहरण के साथ और स्टेप-बाय-स्टेप समझाओ:\n\n" + doubt
                )
                try:
                    res = requests.post(url, json={"contents": [{"parts": [{"text": prompt}]}]}, timeout=20)
                    if res.status_code == 200:
                        ans_text = res.json()["candidates"][0]["content"]["parts"][0]["text"]
                        st.success("👨‍🏫 **AI Mentor का जवाब:**")
                        st.markdown(ans_text)
                    else:
                        st.error(f"❌ API Error: कृपया अपनी Gemini API Key चेक करें। ({res.status_code})")
                except Exception as e:
                    st.error(f"❌ कनेक्शन एरर: {e}")

# ==========================================
# TAB 6: DAILY CADET RANK
# ==========================================
with tab6:
    st.subheader("🏃‍♂️ आज का Cadet चैलेंज")
    t1 = st.checkbox("📚 2 घंटे Class 9 NCERT सेल्फ-स्टडी")
    t2 = st.checkbox("⚡ 10 Mental Maths सवाल हल किए")
    t3 = st.checkbox("🧩 कम से कम 2 Brain Puzzles हल किए")
    t4 = st.checkbox("📖 15 मिनट English रीडिंग / 5 नए शब्द")
    t5 = st.checkbox("🏃‍♂️ 20 मिनट रनिंग / पुश-अप्स / आउटडोर खेल")

    done = sum([t1, t2, t3, t4, t5])
    st.progress(done / 5)
    if done == 5:
        st.balloons()
        st.success("🌟 **आज की रैंक: Lieutenant (Genius Cadet!)** — 5/5 पूरे!")
    elif done >= 3:
        st.info(f"🎖️ **आज की रैंक: Sergeant** — {done}/5 पूरे। शाबाश!")
    else:
        st.warning(f"🫡 **आज की रैंक: New Cadet** — {done}/5 पूरे। आज का टारगेट पूरा करो!")
