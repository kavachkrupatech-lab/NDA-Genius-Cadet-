import streamlit as st
import random

# पेज सेटअप
st.set_page_config(page_title="NDA Genius Cadet - Class 9", page_icon="🎖️", layout="centered")

st.title("🎖️ NDA Genius Cadet")
st.caption("Class 9 Foundation | Brain Gym • NDA Quiz • SSB Officer Mindset")

# Session State सेटअप (स्कोर और सवाल याद रखने के लिए)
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

# 4 मुख्य टैब
tab1, tab2, tab3, tab4 = st.tabs(["⚡ Mental Maths", "🎯 NDA Quiz", "🎖️ SSB Mindset", "🏃‍♂️ Daily Rank"])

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
# TAB 2: CLASS 9 + NDA FOUNDATION QUIZ
# ==========================================
with tab2:
    st.subheader("🎯 Class 9 + NDA Foundation Quiz")

    quiz_data = [
        {
            "subject": "Science (Physics)",
            "q": "न्यूटन के किस नियम को 'जड़त्व का नियम' (Law of Inertia) कहा जाता है?",
            "options": ["पहला नियम (First Law)", "दूसरा नियम (Second Law)", "तीसरा नियम (Third Law)", "गुरुत्वाकर्षण नियम"],
            "ans": "पहला नियम (First Law)",
            "exp": "न्यूटन का पहला नियम कहता है कि कोई वस्तु तब तक स्थिर या गति में रहती है, जब तक उस पर कोई बाहरी बल न लगाया जाए।"
        },
        {
            "subject": "Maths (Class 9)",
            "q": "यदि किसी त्रिभुज (Triangle) के दो कोण 55° और 65° हैं, तो तीसरा कोण कितना होगा?",
            "options": ["50°", "60°", "70°", "80°"],
            "ans": "60°",
            "exp": "त्रिभुज के तीनों कोणों का योग हमेशा 180° होता है। 180° - (55° + 65°) = 180° - 120° = 60°।"
        },
        {
            "subject": "NDA English (Vocab)",
            "q": "'COURAGEOUS' शब्द का सबसे सही पर्यायवाची (Synonym) कौन-सा है?",
            "options": ["Timid (डरपोक)", "Brave (बहादुर)", "Lazy (आलसी)", "Weak (कमज़ोर)"],
            "ans": "Brave (बहादुर)",
            "exp": "Courageous का मतलब 'साहसी' होता है, जो Brave का समानार्थी शब्द है। NDA में ऐसे Synonyms हर साल आते हैं।"
        },
        {
            "subject": "NDA GK (Defence)",
            "q": "National Defence Academy (NDA) का मुख्यालय कहाँ स्थित है?",
            "options": ["देहरादून", "खड़कवासला (पुणे)", "नई दिल्ली", "जोधपुर"],
            "ans": "खड़कवासला (पुणे)",
            "exp": "NDA महाराष्ट्र के पुणे में खड़कवासला में स्थित है। यहाँ आर्मी, नेवी और एयरफोर्स के कैडेट्स को एक साथ ट्रेनिंग दी जाती है।"
        },
        {
            "subject": "Science (Chemistry)",
            "q": "शुद्ध जल (Pure Water) का pH मान कितना होता है?",
            "options": ["5", "7", "9", "14"],
            "ans": "7",
            "exp": "7 से कम pH अम्लीय (Acidic), 7 से ज़्यादा क्षारीय (Basic) और ठीक 7 उदासीन (Neutral) होता है। शुद्ध पानी Neutral होता है।"
        },
        {
            "subject": "Maths (NDA Logic)",
            "q": "सबसे छोटी अभाज्य संख्या (Smallest Prime Number) कौन-सी है?",
            "options": ["0", "1", "2", "3"],
            "ans": "2",
            "exp": "2 सबसे छोटी और एकमात्र सम (Even) अभाज्य संख्या है। 1 को Prime Number नहीं माना जाता।"
        },
        {
            "subject": "NDA GK (History)",
            "q": "हल्दीघाटी का प्रसिद्ध युद्ध (1576) महाराणा प्रताप और किसकी सेना के बीच हुआ था?",
            "options": ["बाबर", "अकबर", "औरंगज़ेब", "शेरशाह सूरी"],
            "ans": "अकबर",
            "exp": "18 जून 1576 को हल्दीघाटी में महाराणा प्रताप और अकबर की सेना (जिसका नेतृत्व मानसिंह कर रहे थे) के बीच युद्ध हुआ था।"
        }
    ]

    if "q_idx" not in st.session_state:
        st.session_state.q_idx = 0
    if "quiz_score" not in st.session_state:
        st.session_state.quiz_score = 0

    item = quiz_data[st.session_state.q_idx]
    st.markdown(f"**विषय:** `{item['subject']}` | **सवाल {st.session_state.q_idx + 1} / {len(quiz_data)}**")
    st.write(f"#### {item['q']}")

    choice = st.radio("अपना विकल्प चुनें:", item["options"], key=f"radio_{st.session_state.q_idx}")

    c_q1, c_q2 = st.columns(2)
    with c_q1:
        if st.button("जवाब लॉक करें 🔒", use_container_width=True):
            if choice == item["ans"]:
                st.success(f"✅ बिल्कुल सही! \n\n**क्यों?** {item['exp']}")
                st.session_state.quiz_score += 1
            else:
                st.error(f"❌ गलत जवाब। सही उत्तर है: **{item['ans']}**\n\n**क्यों?** {item['exp']}")
    with c_q2:
        if st.button("अगला सवाल ➡️", use_container_width=True):
            st.session_state.q_idx = (st.session_state.q_idx + 1) % len(quiz_data)
            st.rerun()

# ==========================================
# TAB 3: SSB OFFICER MINDSET (WAT & SRT)
# ==========================================
with tab3:
    st.subheader("🎖️ SSB Officer Mindset Practice")
    st.caption("NDA इंटरव्यू में आपकी पॉजिटिव सोच और सही फैसले लेने की ताकत देखी जाती है।")

    st.markdown("#### 1️⃣ WAT (Word Association Test)")
    wat_words = {
        "FAILURE (असफलता)": "Failure teaches valuable lessons that lead to future success. (असफलता हमें वो सबक सिखाती है जो आगे जीत दिलाते हैं।)",
        "DISCIPLINE (अनुशासन)": "Discipline turns daily small efforts into extraordinary achievements. (अनुशासन रोज़ की छोटी मेहनत को बड़ी सफलता में बदल देता है।)",
        "TEAM (टीम)": "A united team overcomes the toughest challenges easily. (एकजुट टीम सबसे कठिन चुनौती को भी आसानी से जीत लेती है।)",
        "RISK (जोखिम)": "Calculated risk with proper planning brings great success. (सही प्लानिंग के साथ लिया गया रिस्क बड़ी कामयाबी दिलाता है।)"
    }
    selected_word = st.selectbox("प्रैक्टिस के लिए शब्द चुनें:", list(wat_words.keys()))
    user_wat = st.text_input(f"'{selected_word}' पर एक छोटा और पॉजिटिव वाक्य (English या Hindi में) लिखें:")
    if st.button("ऑफिसर का उदाहरण देखें 💡", key="wat_btn"):
        if user_wat.strip():
            st.success("बढ़िया कोशिश! अब इसे एक आदर्श SSB उदाहरण से मिलाएं:")
        st.info(f"**Officer Example:** {wat_words[selected_word]}")

    st.divider()

    st.markdown("#### 2️⃣ SRT (Situation Reaction Test)")
    srt_list = [
        {
            "sit": "आप स्कूल जा रहे हैं और रास्ते में देखते हैं कि एक बुज़ुर्ग आदमी का सामान सड़क पर गिर गया है और उन्हें चोट लग गई है। आपके एग्जाम में 20 मिनट बाकी हैं। आप क्या करेंगे?",
            "ideal": "तुरंत रुककर बुज़ुर्ग को सहारा देंगे, सुरक्षित किनारे बैठाएंगे, पास के किसी व्यक्ति या दुकानदार से उनकी मदद/प्राथमिक उपचार सुनिश्चित करेंगे, और फिर तेज़ी से स्कूल पहुँचकर एग्जाम देंगे।"
        },
        {
            "sit": "आपकी क्लास का एक दोस्त परीक्षा में नकल करने के लिए आपसे मदद मांगता है। आप क्या करेंगे?",
            "ideal": "विनम्रता से लेकिन साफ मना कर देंगे। परीक्षा के बाद उसे समझाएंगे और अगले टेस्ट के लिए खुद उसके साथ बैठकर कठिन टॉपिक्स की तैयारी करवाएंगे।"
        }
    ]
    srt_choice = st.radio("सिचुएशन चुनें:", [0, 1], format_func=lambda x: f"Situation {x+1}")
    st.warning(srt_list[srt_choice]["sit"])
    user_srt = st.text_area("आपका फैसला क्या होगा? यहाँ लिखें:")
    if st.button("सही ऑफिसर एक्शन देखें 🎖️", key="srt_btn"):
        st.success(f"**Ideal Officer Action:** {srt_list[srt_choice]['ideal']}")

# ==========================================
# TAB 4: DAILY CADET ROUTINE & RANK
# ==========================================
with tab4:
    st.subheader("🏃‍♂️ आज का Cadet चैलेंज")
    st.write("जो काम आज पूरे हो गए हैं, उन पर टिक लगाएं:")

    t1 = st.checkbox("📚 2 घंटे Class 9 NCERT सेल्फ-स्टडी (Maths + Science)")
    t2 = st.checkbox("⚡ कम से कम 10 Mental Maths सवाल हल किए")
    t3 = st.checkbox("📖 15 मिनट English रीडिंग और 5 नए शब्द सीखे")
    t4 = st.checkbox("🏃‍♂️ 20 मिनट रनिंग / पुश-अप्स / आउटडोर खेल")
    t5 = st.checkbox("🧠 मोबाइल पर बिना काम के रील्स से दूरी रखी")

    done_count = sum([t1, t2, t3, t4, t5])
    progress = done_count / 5
    st.progress(progress)

    if done_count == 5:
        rank = "🌟 Lieutenant (Genius Cadet!)"
        st.balloons()
        st.success(f"**आज की रैंक:** {rank} — 5/5 टास्क पूरे! यही अनुशासन NDA दिलाएगा।")
    elif done_count >= 3:
        rank = "🎖️ Sergeant (अच्छी प्रोग्रेस)"
        st.info(f"**आज की रैंक:** {rank} — {done_count}/5 पूरे। बस थोड़ा और दम लगाओ!")
    else:
        rank = "🫡 New Cadet (शुरुआत)"
        st.warning(f"**आज की रैंक:** {rank} — {done_count}/5 पूरे। आज के टारगेट पूरे करो!")
