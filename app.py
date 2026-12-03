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
        # 1. Google से आपकी Key पर चालू मॉडल्स की लिस्ट मंगाना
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

        # सबसे तेज़ 'flash' मॉडल को पहले चुनना
        flash_models = [m for m in valid_models if "flash" in m.lower()]
        chosen_model = flash_models[0] if flash_models else valid_models[0]

        # 2. चुने हुए मॉडल से जवाब मंगाना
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
        q
