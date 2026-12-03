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

# AI कॉल करने का स्मार्ट फंक्शन (अपने आप सही मॉडल ढूंढेगा)
def ask_gemini(prompt_text, api_key):
    clean_key = api_key.strip()
    try:
        list_url = f"https://generativelanguage.googleapis.com/v1beta/models?key={clean_key}"
        list_res = requests.get(list_url, timeout=15)
        if list_res.status_code != 200:
            return False, f"API Key में दिक्कत है ({list_res.status_code}): {list_res.text}"
        
        models_data = list_res.json().get("models", [])
        valid_models = [
            m["name"] for m in models_data
            if "generateContent" in m.get("supportedGenerationMethods", [])
            and "gemini" in m["name"].lower()
        ]
        
        if not valid_models:
            return False, "इस API Key पर कोई Gemini मॉडल उपलब्ध नहीं मिला।"
        
        flash_models = [m for m in valid_models if "flash" in m.lower()]
        chosen_model = flash_models[0] if flash_models else valid_models[0]

        gen_url = f"https://generativelanguage.googleapis.com/v1beta/{chosen_model}:generateContent?key={clean_key}"
        res = requests.post(gen_url, json={"contents": [{"parts": [{"text": prompt_text}]}]}, timeout=30)
        if res.status_code == 200:
            return True, res.json()["candidates"][0]["content"]["parts"][0]["text"]
        else:
            return False, f"{chosen_model} ({res.status_code}): {res.text}"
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
                    st.error(f"❌ API Error: {res_text}")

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

