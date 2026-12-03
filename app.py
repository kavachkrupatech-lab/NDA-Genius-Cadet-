import streamlit as st
import random
import requests

# पेज सेटअप
st.set_page_config(page_title="All-in-One Study Genius v5", page_icon="🎓", layout="centered")

st.title("🎓 All-in-One Study Genius")
st.caption("Class 1-12 • सच्चा इतिहास • NDA • Railway • AI Mentor")

# साइडबार: फ्री AI Mentor के लिए Gemini API Key
with st.sidebar:
    st.header("🤖 AI सेटिंग्स")
    gemini_key = st.text_input("Free Gemini API Key डालें:", type="password", placeholder="AIzaSy...")
    st.caption("फ्री Key बनाने के लिए aistudio.google.com पर जाएं। बिना Key के भी इतिहास, पहाड़े, Maths, Quiz और Puzzles 100% फ्री चलेंगे।")

# AI कॉल करने का स्मार्ट फंक्शन (सिर्फ टेक्स्ट मॉडल चुनेगा)
def ask_gemini(prompt_text, api_key):
    clean_key = api_key.strip()
    try:
        list_url = f"https://generativelanguage.googleapis.com/v1beta/models?key={clean_key}"
        list_res = requests.get(list_url, timeout=15)
        if list_res.status_code != 200:
            return False, f"API Key एरर ({list_res.status_code}): कृपया अपनी Key दोबारा चेक करें।"

        models_data = list_res.json().get("models", [])
        skip_words = ["tts", "audio", "image", "vision", "embedding", "robotics", "computer"]
        valid_models = [
            m["name"] for m in models_data
            if "generateContent" in m.get("supportedGenerationMethods", [])
            and "gemini" in m["name"].lower()
            and not any(w in m["name"].lower() for w in skip_words)
        ]

        preferred = [m for m in valid_models if "flash" in m.lower() and "preview" not in m.lower()]
        others = [m for m in valid_models if m not in preferred]
        ordered_models = preferred + others

        last_error = "कोई टेक्स्ट मॉडल नहीं मिला।"
        for chosen_model in ordered_models[:12]:

            gen_url = f"https://generativelanguage.googleapis.com/v1beta/{chosen_model}:generateContent?key={clean_key}"
            res = requests.post(gen_url, json={"contents": [{"parts": [{"text": prompt_text}]}]}, timeout=30)
            if res.status_code == 200:
                return True, res.json()["candidates"][0]["content"]["parts"][0]["text"]
            last_error = f"{chosen_model} ({res.status_code})"

        return False, last_error
    except Exception as e:
        return False, str(e)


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

# 9 मुख्य टैब
tab_school, tab_hist, tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "🏫 Class 1-12", "📜 सच्चा इतिहास", "⚡ Maths", "🎯 NDA Quiz", "🚆 Railway & CA", "🧩 Puzzles", "🎖️ SSB", "🤖 AI Teacher", "🏃‍♂️ Rank"
])

# ==========================================
# TAB 1: CLASS 1 TO 12 (ALL SUBJECTS)
# ==========================================
with tab_school:
    st.subheader("🏫 क्लास 1 से 12 — आसान पढ़ाई")
    c_col1, c_col2 = st.columns(2)
    with c_col1:
        selected_class = st.selectbox("अपनी क्लास चुनें:", [f"Class {i}" for i in range(1, 13)], index=8)

    class_num = int(selected_class.split()[1])
    if class_num <= 5:
        subjects = ["Hindi (हिंदी)", "English", "Maths (गणित)", "EVS (पर्यावरण)", "GK & Moral Science"]
    elif class_num <= 10:
        subjects = ["Maths (गणित)", "Science (विज्ञान)", "Social Science (सामाजिक विज्ञान)", "English", "Hindi (हिंदी)", "Sanskrit / Computer"]
    else:
        subjects = ["Physics", "Chemistry", "Maths", "Biology", "History", "Geography", "Political Science", "Economics", "Accountancy", "English", "Hindi"]

    with c_col2:
        selected_subject = st.selectbox("विषय चुनें:", subjects)

    topic_name = st.text_input("पाठ या टॉपिक का नाम लिखें:", placeholder="उदाहरण: प्रकाश संश्लेषण, भिन्न, न्यूटन के नियम, या Tense")
    study_mode = st.radio("कैसे पढ़ना चाहते हैं?", [
        "📖 आसान भाषा में समझें (उदाहरण के साथ)",
        "📝 शॉर्ट नोट्स (एग्जाम रिवीजन के लिए)",
        "❓ 5 ज़रूरी प्रश्न-उत्तर (Important Q&A)",
        "🎯 5 प्रैक्टिस सवाल (MCQ टेस्ट)"
    ])

    if st.button("पढ़ाई शुरू करें 🚀", key="school_go", use_container_width=True):
        if not gemini_key:
            st.warning("⚠️ ऊपर बाईं ओर `>>` दबाकर साइडबार में अपनी फ्री **Gemini API Key** डालें।")
        elif not topic_name.strip():
            st.warning("कृपया पहले किसी पाठ या टॉपिक का नाम लिखें।")
        else:
            with st.spinner("स्टडी मटेरियल तैयार हो रहा है..."):
                school_prompt = (
                    f"तुम एक अनुभवी भारतीय स्कूल टीचर हो। छात्र {selected_class} में है, विषय '{selected_subject}', टॉपिक '{topic_name}'। "
                    f"मांग: '{study_mode}'। कृपया {selected_class} के बच्चे की उम्र के हिसाब से बहुत आसान हिंदी/हिंग्लिश में उदाहरण देकर समझाओ।"
                )
                ok, res_text = ask_gemini(school_prompt, gemini_key)
                if ok:
                    st.success(f"✅ {selected_class} | {selected_subject} — {topic_name}")
                    st.markdown(res_text)
                else:
                    st.error(f"❌ {res_text}")

    st.divider()
    with st.expander("🔢 पहाड़े सीखें (Tables 2 से 20 — 100% फ्री / ऑफलाइन)"):
        t_num = st.slider("किस संख्या का पहाड़ा देखना है?", 2, 20, 12)
        st.markdown("  \n".join([f"**{t_num} × {i} = {t_num * i}**" for i in range(1, 11)]))

# ==========================================
# TAB 2: सच्चा इतिहास (VERIFIED REAL HISTORY)
# ==========================================
with tab_hist:
    st.subheader("📜 भारत व राजस्थान का सच्चा इतिहास")
    st.caption("केवल ऐतिहासिक रूप से प्रमाणित घटनाएँ — सटीक तारीख और तथ्यों के साथ")

    history_events = [
        {
            "cat": "राजस्थान का गौरव",
            "title": "दिवेर का युद्ध (मेवाड़ की ऐतिहासिक जीत)",
            "date": "अक्टूबर 1582 (विजयादशमी)",
            "fact": "हल्दीघाटी (18 जून 1576) के बाद महाराणा प्रताप ने अपनी सेना फिर से संगठित की और 1582 में दिवेर (राजसमंद) की मुगल चौकी पर हमला किया। इस युद्ध में महाराणा प्रताप और कुंवर अमर सिंह ने मुगल सेनापति सुल्तान खान को पराजित किया और मेवाड़ के 36 मुगल ठिकानों को मुक्त कराया।",
            "source": "इतिहासकार कर्नल जेम्स टॉड ने इसे 'मेवाड़ का मैराथन' कहा है। यह मेवाड़ की पूर्ण वापसी का सबसे बड़ा ऐतिहासिक मोड़ था।"
        },
        {
            "cat": "राजस्थान का गौरव",
            "title": "कुंभलगढ़ और मेहरानगढ़ दुर्ग का निर्माण",
            "date": "1448–1458 (कुंभलगढ़) | 12 मई 1459 (मेहरानगढ़)",
            "fact": "महाराणा कुंभा ने शिल्पी मंडन की देखरेख में कुंभलगढ़ दुर्ग बनवाया, जिसकी 36 किमी लंबी दीवार विश्व की दूसरी सबसे लंबी दीवार है। वहीं, मारवाड़ के शासक राव जोधा ने 12 मई 1459 को जोधपुर की चिड़ियाटूक पहाड़ी पर अजेय मेहरानगढ़ दुर्ग की नींव रखी।",
            "source": "कुंभलगढ़ आज UNESCO विश्व धरोहर स्थल है और यहीं 9 मई 1540 को महाराणा प्रताप का जन्म हुआ था।"
        },
        {
            "cat": "स्वतंत्रता संग्राम",
            "title": "1857 की क्रांति और मारवाड़ (आउवा) का संघर्ष",
            "date": "10 मई 1857 (मेरठ) | सितंबर 1857 (बिथौड़ा व चेलावास)",
            "fact": "भारत के प्रथम स्वतंत्रता संग्राम की शुरुआत 10 मई 1857 को मेरठ से हुई। राजस्थान में आउवा (पाली) के ठाकुर कुशाल सिंह चंपावत के नेतृत्व में क्रांतिकारियों ने 8 सितंबर 1857 (बिथौड़ा) और 18 सितंबर 1857 (चेलावास) के युद्धों में अंग्रेजों की सेना को करारी शिकस्त दी थी।",
            "source": "चेलावास का युद्ध इतिहास में 'गोरे और कालों का युद्ध' के नाम से दर्ज है और पाली-मारवाड़ की वीरता का प्रमाण है।"
        },
        {
            "cat": "स्वतंत्रता संग्राम",
            "title": "आज़ाद हिंद सरकार की स्थापना (नेताजी सुभाष चंद्र बोस)",
            "date": "21 अक्टूबर 1943 (सिंगापुर)",
            "fact": "नेताजी सुभाष चंद्र बोस ने सिंगापुर में स्वतंत्र भारत की अस्थायी सरकार (आज़ाद हिंद सरकार) की स्थापना की और आज़ाद हिंद फौज (INA) का नेतृत्व किया। 14 अप्रैल 1944 को कर्नल शौकत मलिक ने मणिपुर के मोइरांग में पहली बार भारतीय धरती पर तिरंगा फहराया।",
            "source": "जापान, जर्मनी और इटली समेत 9 देशों ने इस अस्थायी सरकार को आधिकारिक मान्यता दी थी।"
        },
        {
            "cat": "महान शासक",
            "title": "छत्रपति शिवाजी महाराज का राज्याभिषेक",
            "date": "6 जून 1674 (रायगढ़ दुर्ग)",
            "fact": "छत्रपति शिवाजी महाराज ने 'हिंदवी स्वराज्य' की स्थापना की और 6 जून 1674 को रायगढ़ किले में उनका विधिवत राज्याभिषेक हुआ। उन्होंने भारत की पहली आधुनिक नौसेना (Navy) की नींव भी रखी, जिसके कारण उन्हें 'भारतीय नौसेना का जनक' कहा जाता है।",
            "source": "उनकी प्रशासनिक व्यवस्था 'अष्टप्रधान मंडल' आज भी सुशासन के बेहतरीन मॉडल के रूप में पढ़ाई जाती है।"
        },
        {
            "cat": "प्राचीन भारत",
            "title": "सिंधु घाटी सभ्यता (हड़प्पा और मोहनजोदड़ो)",
            "date": "लगभग 2600 ईसा पूर्व से 1900 ईसा पूर्व",
            "fact": "यह विश्व की सबसे प्राचीन और उन्नत शहरी सभ्यताओं में से एक थी। यहाँ पक्की ईंटों के घर, ढकी हुई नालियाँ, स्नानागार और राजस्थान के कालीबंगा (हनुमानगढ़) में विश्व के सबसे पुराने जुते हुए खेत के प्रमाण मिले हैं।",
            "source": "भारतीय पुरातत्व सर्वेक्षण (ASI) की खुदाई और कार्बन डेटिंग से प्रमाणित।"
        }
    ]

    h_cat = st.selectbox("इतिहास की श्रेणी चुनें:", ["सभी", "राजस्थान का गौरव", "स्वतंत्रता संग्राम", "महान शासक", "प्राचीन भारत"])
    f_hist = history_events if h_cat == "सभी" else [h for h in history_events if h["cat"] == h_cat]

    for ev in f_hist:
        with st.expander(f"📌 {ev['title']} ({ev['date']})"):
            st.markdown(f"**सच्ची घटना:** {ev['fact']}")
            st.info(f"**ऐतिहासिक महत्व / प्रमाण:** {ev['source']}")

    st.divider()
    st.markdown("#### 🔍 किसी भी ऐतिहासिक घटना का सच जानें (AI Fact-Check)")
    hist_query = st.text_input("किस युद्ध, राजा या घटना के बारे में जानना है?", placeholder="उदाहरण: हल्दीघाटी का युद्ध, भगत सिंह, या मौर्य साम्राज्य")
    if st.button("सच्चा इतिहास जानें 📜", key="hist_ai_btn", use_container_width=True):
        if not gemini_key:
            st.warning("⚠️ इसके लिए ऊपर बाईं ओर `>>` दबाकर साइडबार में अपनी फ्री **Gemini API Key** डालें।")
        elif not hist_query.strip():
            st.warning("कृपया किसी घटना या महापुरुष का नाम लिखें।")
        else:
            with st.spinner("प्रमाणित ऐतिहासिक तथ्य निकाले जा रहे हैं..."):
                h_prompt = (
                    f"तुम एक निष्पक्ष और विद्वान भारतीय इतिहासकार हो। विषय: '{hist_query}'। "
                    f"कृपया इस विषय के बारे में केवल 100% ऐतिहासिक रूप से प्रमाणित और सच्ची जानकारी हिंदी में दो: "
                    f"1) सही तारीख और स्थान, 2) मुख्य सच्ची घटना (पॉइंट्स में), 3) ऐतिहासिक प्रमाण या स्रोत। "
                    f"कोई भी झूठी कहानी, अफवाह या बिना सबूत की बात बिल्कुल मत लिखना।"
                )
                ok, h_text = ask_gemini(h_prompt, gemini_key)
                if ok:
                    st.success(f"📜 **प्रमाणित इतिहास: {hist_query}**")
                    st.markdown(h_text)
                else:
                    st.error(f"❌ {h_text}")

# ==========================================
# TAB 3: MENTAL MATHS GYM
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
# TAB 4: CLASS 9 + NDA FOUNDATION QUIZ
# ==========================================
with tab2:
    st.subheader("🎯 Class 9 + NDA Foundation Quiz")
    all_quiz = [
        {"sub": "Science", "q": "न्यूटन के किस नियम को 'जड़त्व का नियम' (Law of Inertia) कहा जाता है?", "opt": ["पहला नियम", "दूसरा नियम", "तीसरा नियम", "गुरुत्वाकर्षण नियम"], "ans": "पहला नियम", "exp": "पहला नियम कहता है कि कोई वस्तु तब तक स्थिर या गति में रहती है जब तक बाहरी बल न लगे।"},
        {"sub": "Science", "q": "शुद्ध जल (Pure Water) का pH मान कितना होता है?", "opt": ["5", "7", "9", "14"], "ans": "7", "exp": "7 उदासीन (Neutral) होता है।"},
        {"sub": "Maths", "q": "यदि किसी त्रिभुज के दो कोण 55° और 65° हैं, तो तीसरा कोण कितना होगा?", "opt": ["50°", "60°", "70°", "80°"], "ans": "60°", "exp": "त्रिभुज के तीनों कोणों का योग 180° होता है। 180 - 120 = 60°।"},
        {"sub": "Maths", "q": "यदि x + 1/x = 5 हो, तो x² + 1/x² का मान क्या होगा?", "opt": ["25", "23", "27", "20"], "ans": "23", "exp": "(x + 1/x)² = x² + 1/x² + 2 => 25 - 2 = 23।"},
        {"sub": "English", "q": "'COURAGEOUS' शब्द का सही Synonym क्या है?", "opt": ["Timid", "Brave", "Lazy", "Weak"], "ans": "Brave", "exp": "Courageous का मतलब 'साहसी' होता है।"},
        {"sub": "GK", "q": "National Defence Academy (NDA) कहाँ स्थित है?", "opt": ["देहरादून", "खड़कवासला (पुणे)", "नई दिल्ली", "जोधपुर"], "ans": "खड़कवासला (पुणे)", "exp": "NDA पुणे के खड़कवासला में स्थित है।"},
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
# TAB 5: RAILWAY & CURRENT AFFAIRS
# ==========================================
with tab3:
    st.subheader("🚆 Railway, Current Affairs & Competition")
    comp_quiz = [
        {"cat": "Railway Special", "q": "भारत में पहली यात्री ट्रेन कब और कहाँ चली थी?", "opt": ["1853 (बंबई से ठाणे)", "1857 (दिल्ली से आगरा)", "1860 (कोलकाता से हावड़ा)", "1850 (चेन्नई से बेंगलुरु)"], "ans": "1853 (बंबई से ठाणे)", "exp": "16 अप्रैल 1853 को बंबई से ठाणे के बीच 34 किमी चली थी।"},
        {"cat": "Railway Special", "q": "भारतीय रेलवे की स्वदेशी ट्रेन टक्कर रोधी प्रणाली का नाम क्या है?", "opt": ["रक्षक", "कवच (Kavach)", "सुरक्षा", "गतिमान"], "ans": "कवच (Kavach)", "exp": "'कवच' स्वदेशी ऑटोमैटिक ट्रेन प्रोटेक्शन सिस्टम है।"},
        {"cat": "Current Affairs & GK", "q": "भारत का पहला मानव अंतरिक्ष मिशन कौन-सा है?", "opt": ["चंद्रयान-4", "गगनयान (Gaganyaan)", "आदित्य-L1", "सूर्ययान"], "ans": "गगनयान (Gaganyaan)", "exp": "ISRO का 'गगनयान' मिशन भारत का पहला मानवयुक्त अंतरिक्ष मिशन है।"},
        {"cat": "General Science (RRB)", "q": "विटामिन C की कमी से कौन-सा रोग होता है?", "opt": ["रतौंधी", "बेरी-बेरी", "स्कर्वी (Scurvy)", "रिकेट्स"], "ans": "स्कर्वी (Scurvy)", "exp": "विटामिन C की कमी से स्कर्वी रोग होता है।"},
    ]
    cat_filter = st.selectbox("कैटेगरी चुनें:", ["All", "Railway Special", "Current Affairs & GK", "General Science (RRB)"], key="comp_cat")
    f_comp = comp_quiz if cat_filter == "All" else [q for q in comp_quiz if q["cat"] == cat_filter]

    if "comp_idx" not in st.session_state or st.session_state.comp_idx >= len(f_comp):
        st.session_state.comp_idx = 0

    c_item = f_comp[st.session_state.comp_idx]
    st.write(f"#### {c_item['q']}")
    c_choice = st.radio("सही उत्तर चुनें:", c_item["opt"], key=f"comp_rad_{cat_filter}_{st.session_state.comp_idx}")

    cc1, cc2 = st.columns(2)
    with cc1:
        if st.button("चेक करें ✅", key="comp_check", use_container_width=True):
            if c_choice == c_item["ans"]:
                st.success(f"✅ सही! {c_item['exp']}")
            else:
                st.error(f"❌ गलत। सही उत्तर: **{c_item['ans']}** ({c_item['exp']})")
    with cc2:
        if st.button("अगला सवाल ➡️", key="comp_next", use_container_width=True):
            st.session_state.comp_idx = (st.session_state.comp_idx + 1) % len(f_comp)
            st.rerun()

    st.divider()
    ai_topic = st.selectbox("AI से किस टॉपिक के 5 नए सवाल चाहिए?", ["Railway RRB NTPC & Group D GK", "India & World Current Affairs", "SSC & Police Exam GK"])
    if st.button("5 नए प्रैक्टिस सवाल जनरेट करें ✨", use_container_width=True):
        if not gemini_key:
            st.warning("⚠️ साइडबार (`>>`) में अपनी फ्री Gemini API Key डालें।")
        else:
            with st.spinner("सवाल तैयार हो रहे हैं..."):
                p = f"भारतीय कंपटीशन एग्जाम के लिए '{ai_topic}' पर 5 महत्वपूर्ण MCQ सवाल हिंदी में बनाओ, नीचे सही उत्तर और 1 लाइन व्याख्या भी दो।"
                ok, text = ask_gemini(p, gemini_key)
                if ok:
                    st.markdown(text)
                else:
                    st.error(f"❌ {text}")

# ==========================================
# TAB 6: BRAIN PUZZLES
# ==========================================
with tab4:
    st.subheader("🧩 जीनियस ब्रेन पज़ल (Logic & IQ)")
    puzzles = [
        {"p": "सीरीज़ पूरी करें: 2, 6, 12, 20, 30, ?", "a": "42", "h": "अंतर देखें: +4, +6, +8, +10, अगला +12 (30 + 12 = 42)।"},
        {"p": "अगर 3 बिल्लियाँ 3 मिनट में 3 चूहे पकड़ती हैं, तो 100 बिल्लियाँ 100 चूहे कितने मिनट में पकड़ेंगी?", "a": "3 मिनट", "h": "हर बिल्ली 3 मिनट में 1 चूहा पकड़ती है, इसलिए 100 बिल्लियाँ एक साथ 3 मिनट में 100 चूहे पकड़ लेंगी!"},
        {"p": "अगर CAT = 24 है (C=3, A=1, T=20), तो DOG = ?", "a": "26", "h": "D=4, O=15, G=7 => 4 + 15 + 7 = 26।"}
    ]
    p_idx = st.selectbox("पज़ल चुनें:", range(len(puzzles)), format_func=lambda i: f"Puzzle #{i+1}")
    st.warning(f"### 🤔 {puzzles[p_idx]['p']}")
    st.text_input("अपना जवाब लिखें:", key=f"puz_in_{p_idx}")
    if st.button("सही जवाब और लॉजिक देखें 💡", key=f"puz_btn_{p_idx}"):
        st.success(f"**सही जवाब:** {puzzles[p_idx]['a']}\n\n**लॉजिक:** {puzzles[p_idx]['h']}")

# ==========================================
# TAB 7: SSB OFFICER MINDSET
# ==========================================
with tab5:
    st.subheader("🎖️ SSB Officer Mindset")
    wat_words = {
        "FAILURE (असफलता)": "Failure teaches valuable lessons that lead to future success.",
        "DISCIPLINE (अनुशासन)": "Discipline turns daily small efforts into extraordinary achievements.",
        "LEADER (नेता)": "A true leader inspires others by setting an example."
    }
    w = st.selectbox("WAT शब्द चुनें:", list(wat_words.keys()))
    st.text_input(f"'{w}' पर एक पॉजिटिव वाक्य लिखें:")
    if st.button("ऑफिसर उदाहरण देखें 💡", key="wat_b"):
        st.info(f"**Officer Example:** {wat_words[w]}")

# ==========================================
# TAB 8: FREE AI MENTOR
# ==========================================
with tab6:
    st.subheader("🤖 AI Mentor (कुछ भी पूछें)")
    doubt = st.text_area("अपना सवाल लिखें:", placeholder="Class 1-12, NDA, Railway या इतिहास से जुड़ा कोई भी सवाल...")
    if st.button("AI टीचर से पूछें 🚀", use_container_width=True):
        if not gemini_key:
            st.warning("⚠️ ऊपर बाईं ओर `>>` दबाकर साइडबार में अपनी फ्री **Gemini API Key** डालें।")
        elif not doubt.strip():
            st.warning("कृपया पहले अपना सवाल लिखें।")
        else:
            with st.spinner("AI टीचर जवाब तैयार कर रहे हैं..."):
                prompt = f"तुम एक शानदार भारतीय शिक्षक हो। नीचे दिए गए सवाल का जवाब आसान हिंदी/हिंग्लिश में, उदाहरण के साथ और केवल सच्चे तथ्यों के आधार पर दो:\n\n{doubt}"
                ok, ans_text = ask_gemini(prompt, gemini_key)
                if ok:
                    st.success("👨‍🏫 **AI Mentor का जवाब:**")
                    st.markdown(ans_text)
                else:
                    st.error(f"❌ {ans_text}")

# ==========================================
# TAB 9: DAILY STUDY RANK
# ==========================================
with tab7:
    st.subheader("🏃‍♂️ आज का स्टडी चैलेंज")
    t1 = st.checkbox("📚 2 घंटे स्कूल / कंपटीशन सेल्फ-स्टडी")
    t2 = st.checkbox("⚡ 10 Mental Maths सवाल हल किए")
    t3 = st.checkbox("📜 इतिहास या करंट अफेयर्स पढ़ा")
    t4 = st.checkbox("📖 15 मिनट English रीडिंग / 5 नए शब्द")
    t5 = st.checkbox("🏃‍♂️ 20 मिनट आउटडोर खेल / फिटनेस")

    done = sum([t1, t2, t3, t4, t5])
    st.progress(done / 5)
    if done == 5:
        st.balloons()
        st.success("🌟 **आज की रैंक: Super Genius!** — 5/5 पूरे!")
    elif done >= 3:
        st.info(f"🎖️ **आज की रैंक: Rising Star** — {done}/5 पूरे। शाबाश!")
    else:
        st.warning(f"🫡 **आज की रैंक: Beginner** — {done}/5 पूरे। आज का टारगेट पूरा करो!")

# END OF CODE
