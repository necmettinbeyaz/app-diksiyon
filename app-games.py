import streamlit as st
import json
import pandas as pd
from datetime import datetime, timedelta
import os
import random

# ============================================
# SAYFA AYARLARI
# ============================================
st.set_page_config(
    page_title="🎤 Diksiyon Pro",
    page_icon="🎤",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ============================================
# CSS STİLLERİ
# ============================================
st.markdown("""
    <style>
    :root {
        --primary: #667eea;
        --success: #48bb78;
        --danger: #f56565;
        --warning: #ed8936;
        --dark: #1a202c;
    }
    
    .main {
        background: linear-gradient(135deg, #1f2937 0%, #111827 100%);
    }
    
    .stTabs [data-baseweb="tab-list"] {
        gap: 2em;
    }
    
    .card {
        background: white;
        padding: 25px;
        border-radius: 16px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
        margin-bottom: 20px;
    }
    
    .stat-card {
        background: linear-gradient(135deg, rgba(0, 212, 255, 0.1), rgba(0, 153, 255, 0.1));
        padding: 25px;
        border-radius: 16px;
        text-align: center;
        border: 1px solid rgba(0, 212, 255, 0.3);
    }
    
    .streak-info {
        background: linear-gradient(135deg, #fbbf24, #f59e0b);
        color: white;
        padding: 20px;
        border-radius: 12px;
        text-align: center;
        margin-bottom: 20px;
    }

    .game-card {
        background: linear-gradient(135deg, #667eea, #764ba2);
        color: white;
        padding: 20px;
        border-radius: 12px;
        margin: 10px 0;
        cursor: pointer;
        transition: transform 0.2s;
    }

    .game-card:hover {
        transform: scale(1.02);
    }
    </style>
""", unsafe_allow_html=True)

# ============================================
# SESSION STATE BAŞLATMA
# ============================================
if 'users' not in st.session_state:
    st.session_state.users = [
        {
            'id': 1,
            'name': 'Demo Kullanıcı',
            'email': 'test@test.com',
            'password': 'MTIzNDU2',
            'phone': '05XX XXX XXXX',
            'createdDate': datetime.now().isoformat()
        }
    ]

if 'current_user' not in st.session_state:
    st.session_state.current_user = None

if 'words' not in st.session_state:
    st.session_state.words = []

if 'exercises' not in st.session_state:
    st.session_state.exercises = []

if 'streak_days' not in st.session_state:
    st.session_state.streak_days = 0

if 'game_mode' not in st.session_state:
    st.session_state.game_mode = None

if 'game_index' not in st.session_state:
    st.session_state.game_index = 0

if 'game_score' not in st.session_state:
    st.session_state.game_score = 0

# ============================================
# EGZERSİZLER VERİSİ (SADECE BAŞLANGIÇ)
# ============================================
EXERCISES = [
    {
        "id": 1,
        "name": "🫁 Diyafram Nefesi",
        "duration": 300,
        "description": "Diyafram kontrolü, konuşma hacmi ve nefes desteği",
        "steps": [
            "Derin nefes al (4 saniye, diyaframa odaklan - göbeğin şişmeli, göğsün değil)",
            "Rahat otur, omuzlarını aşağıya çek, sırt düz",
            "Ağzından tamamen hava ver (4-5 saniye, fışsss sesini çıkar)",
            "Burnundan 4 sayarak hava al",
            "4 sayarak hava tut",
            "6 sayarak yavaş hava ver",
            "Bunu 5-10 kez tekrarla"
        ],
        "benefits": ["✅ Nefes kontrol", "✅ Ses yüksekliği", "✅ Uzun cümleler"]
    },
    {
        "id": 2,
        "name": "🔊 Güç Nefesi",
        "duration": 240,
        "description": "Uzun cümleleri rahatça söyleyebilme",
        "steps": ["1. Adım", "2. Adım", "3. Adım"],
        "benefits": ["✅ Konuşma dayanıklılığı", "✅ Uzun cümleler"]
    },
    {
        "id": 3,
        "name": "🎭 Tekerleme Egzersizi",
        "duration": 300,
        "description": "Dil çevikliği, artikülasyon ve tempo kontrolü",
        "steps": ["1. Adım", "2. Adım"],
        "benefits": ["✅ Dil çevikliği", "✅ Hafıza güçlenmesi"]
    }
]

# ============================================
# NAVBAR
# ============================================
col1, col2, col3 = st.columns([3, 5, 2])
with col1:
    st.markdown("# 🎤 Diksiyon Pro")

with col3:
    if st.session_state.current_user:
        st.markdown(f"### 👋 {st.session_state.current_user['name']}")
        if st.button("🚪 Çıkış"):
            st.session_state.current_user = None
            st.rerun()

# ============================================
# GİRİŞ / KAYIT
# ============================================
if not st.session_state.current_user:
    st.markdown("---")
    
    tab1, tab2, tab3 = st.tabs(["🔐 Giriş Yap", "📝 Üye Ol", "🔑 Şifre Sıfırla"])
    
    with tab1:
        st.markdown("## Giriş Yapın")
        st.info("💡 **Demo:** test@test.com / 123456")
        
        login_email = st.text_input("📧 E-posta", key="login_email")
        login_password = st.text_input("🔐 Şifre", type="password", key="login_password")
        
        if st.button("Giriş Yap", key="login_btn"):
            import base64
            user = next((u for u in st.session_state.users 
                        if u['email'] == login_email 
                        and u['password'] == base64.b64encode(login_password.encode()).decode()),
                       None)
            
            if user:
                st.session_state.current_user = user
                st.success(f"✅ Hoş geldin!")
                st.rerun()
            else:
                st.error("❌ Hatalı bilgiler!")
    
    with tab2:
        st.markdown("## Üye Olun")
        
        reg_name = st.text_input("👤 Ad-Soyad", key="reg_name")
        reg_phone = st.text_input("📱 Telefon", key="reg_phone")
        reg_email = st.text_input("📧 E-posta", key="reg_email")
        reg_password = st.text_input("🔐 Şifre (min 6)", type="password", key="reg_password")
        
        if st.button("Üye Ol", key="register_btn"):
            if not all([reg_name, reg_phone, reg_email, reg_password]):
                st.error("❌ Tüm alanları doldurun!")
            elif len(reg_password) < 6:
                st.error("❌ Min 6 karakter!")
            elif any(u['email'] == reg_email for u in st.session_state.users):
                st.error("❌ E-posta kayıtlı!")
            else:
                import base64
                new_user = {
                    'id': len(st.session_state.users) + 1,
                    'name': reg_name,
                    'email': reg_email,
                    'password': base64.b64encode(reg_password.encode()).decode(),
                    'phone': reg_phone,
                    'createdDate': datetime.now().isoformat()
                }
                st.session_state.users.append(new_user)
                st.success("✅ Üyelik başarılı!")
    
    with tab3:
        st.markdown("## Şifre Sıfırla")
        forgot_email = st.text_input("📧 E-posta")
        
        if st.button("Gönder"):
            user = next((u for u in st.session_state.users if u['email'] == forgot_email), None)
            if user:
                st.success("✅ temp12345 geçici şifre")
            else:
                st.warning("⚠️ E-posta bulunamadı")

else:
    # ============================================
    # ANA ARAYÜZ
    # ============================================
    
    tab_dashboard, tab_exercises, tab_words, tab_stats, tab_profile = st.tabs(
        ["📊 Dashboard", "🎯 Egzersizler", "📚 Kelimeler", "📈 İstatistikler", "👤 Profil"]
    )
    
    # ============================================
    # DASHBOARD
    # ============================================
    with tab_dashboard:
        st.markdown("## 🎉 Hoş Geldin!")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown("<div class='stat-card'><h3>📅 Bugün</h3><h2>0</h2></div>", unsafe_allow_html=True)
        with col2:
            st.markdown("<div class='stat-card'><h3>⏰ Hafta</h3><h2>0</h2></div>", unsafe_allow_html=True)
        with col3:
            st.markdown("<div class='stat-card'><h3>📖 Kelime</h3><h2>"+str(len(st.session_state.words))+"</h2></div>", unsafe_allow_html=True)
        with col4:
            st.markdown("<div class='stat-card'><h3>🏆 Toplam</h3><h2>0</h2></div>", unsafe_allow_html=True)
    
    # ============================================
    # EGZERSIZLER
    # ============================================
    with tab_exercises:
        st.markdown("## 🎯 Egzersiz Programı")
        
        for exercise in EXERCISES:
            with st.expander(f"{exercise['name']} - {exercise['duration']}s"):
                st.markdown(f"**{exercise['description']}**")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("### 📋 Adımlar:")
                    for step in exercise['steps']:
                        st.markdown(f"• {step}")
                with col2:
                    st.markdown("### ✨ Faydalar:")
                    for benefit in exercise['benefits']:
                        st.markdown(benefit)
                
                if st.button(f"▶ Başla", key=f"ex_{exercise['id']}"):
                    st.success("✅ Başladı!")
    
    # ============================================
    # KELIMELER + OYUNLAR
    # ============================================
    with tab_words:
        st.markdown("## 📚 Kelime Yönetimi")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("➕ Kelime Ekle"):
                st.session_state.show_word_form = True
        with col2:
            if st.button("📤 CSV Yükle"):
                st.session_state.show_csv_upload = True
        with col3:
            if st.button("⬇️ CSV İndir"):
                if st.session_state.words:
                    df = pd.DataFrame(st.session_state.words)
                    csv = df.to_csv(index=False)
                    st.download_button(label="📥 İndir", data=csv, file_name="kelimeler.csv", mime="text/csv")
        
        st.markdown("---")
        
        # Kelime Ekleme Formu
        if st.session_state.get('show_word_form', False):
            with st.form("word_form"):
                st.markdown("### ➕ Yeni Kelime Ekle")
                word = st.text_input("Kelime")
                pronunciation = st.text_input("Okunuşu")
                meaning = st.text_area("Anlamı")
                difficulty = st.selectbox("Zorluk", ["🟢 Kolay", "🟡 Orta", "🔴 Zor"])
                
                if st.form_submit_button("Kaydet"):
                    if all([word, pronunciation, meaning]):
                        new_word = {
                            'id': len(st.session_state.words) + 1,
                            'word': word,
                            'pronunciation': pronunciation,
                            'meaning': meaning,
                            'difficulty': difficulty,
                            'status': 'learning',
                            'dateAdded': datetime.now().isoformat()
                        }
                        st.session_state.words.append(new_word)
                        st.session_state.show_word_form = False
                        st.success("✅ Eklendi!")
                        st.rerun()
        
        # Kelime Listesi
        st.markdown("### 📚 Kelimeler")
        if st.session_state.words:
            col1, col2, col3 = st.columns(3)
            col1.metric("📖 Toplam", len(st.session_state.words))
            col2.metric("✅ Öğrenildi", len([w for w in st.session_state.words if w['status'] == 'learned']))
            col3.metric("🔄 Öğreniliyor", len([w for w in st.session_state.words if w['status'] == 'learning']))
            
            st.markdown("---")
            df = pd.DataFrame(st.session_state.words)
            st.dataframe(df, use_container_width=True)
        else:
            st.info("📚 Kelime ekleyin!")
        
        # ============================================
        # OYUNLAR
        # ============================================
        st.markdown("---")
        st.markdown("### 🎮 Eğlenceli Oyunlar")
        
        game_tabs = st.tabs(["⚡ Hızlı Cevap", "📝 Yazım", "🔤 Eşleştirme", "🎪 Duygu"])
        
        # OYUN 1: HIZLI CEVAP
        with game_tabs[0]:
            st.markdown("#### ⚡ Hızlı Cevap - Anlamını Tahmin Et")
            if st.session_state.words:
                if st.button("🎮 Başla", key="game_quick"):
                    st.session_state.game_mode = "quick"
                    st.session_state.game_index = 0
                    st.rerun()
                
                if st.session_state.game_mode == "quick":
                    if st.session_state.game_index < len(st.session_state.words):
                        word = st.session_state.words[st.session_state.game_index]
                        st.progress((st.session_state.game_index + 1) / len(st.session_state.words))
                        st.markdown(f"### {st.session_state.game_index + 1}/{len(st.session_state.words)}")
                        st.markdown(f"**Okunuş:** {word['pronunciation']}")
                        st.markdown(f"**Kelime:** {word['word']}")
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            if st.button("✅ Biliyorum", key="know_q"):
                                st.session_state.game_score += 1
                                st.session_state.game_index += 1
                                st.rerun()
                        with col2:
                            if st.button("❌ Bilmiyorum", key="dontknow_q"):
                                st.markdown(f"**Cevap:** {word['meaning']}")
                                st.session_state.game_index += 1
                    else:
                        st.success(f"🎉 Tamamlandı! Skor: {st.session_state.game_score}/{len(st.session_state.words)}")
                        st.session_state.game_mode = None
                        st.session_state.game_score = 0
            else:
                st.warning("📚 Kelime ekleyin!")
        
        # OYUN 2: YAZIM
        with game_tabs[1]:
            st.markdown("#### 📝 Yazım Yarışması - Kelimeyi Yazın")
            if st.session_state.words:
                if st.button("🎮 Başla", key="game_spell"):
                    st.session_state.game_mode = "spell"
                    st.session_state.game_index = 0
                    st.session_state.game_score = 0
                    st.rerun()
                
                if st.session_state.game_mode == "spell":
                    if st.session_state.game_index < len(st.session_state.words):
                        word = st.session_state.words[st.session_state.game_index]
                        st.progress((st.session_state.game_index + 1) / len(st.session_state.words))
                        st.markdown(f"### 📝 {st.session_state.game_index + 1}/{len(st.session_state.words)}")
                        st.markdown(f"**Anlam:** {word['meaning']}")
                        st.markdown(f"**Okunuş:** {word['pronunciation']}")
                        
                        user_answer = st.text_input("Kelimeyi yazın:", key=f"spell_{st.session_state.game_index}")
                        
                        if st.button("✅ Cevapla", key="submit_spell"):
                            if user_answer.lower() == word['word'].lower():
                                st.success("✅ Doğru!")
                                st.session_state.game_score += 1
                                st.session_state.game_index += 1
                                st.rerun()
                            else:
                                st.error(f"❌ Yanlış! Doğru: {word['word']}")
                    else:
                        st.success(f"🎉 Bitti! Skor: {st.session_state.game_score}/{len(st.session_state.words)}")
                        st.session_state.game_mode = None
            else:
                st.warning("📚 Kelime ekleyin!")
        
        # OYUN 3: EŞLEŞTIRME
        with game_tabs[2]:
            st.markdown("#### 🔤 Eşleştirme - Anlamı Bul")
            if st.session_state.words and len(st.session_state.words) >= 3:
                if st.button("🎮 Başla", key="game_match"):
                    st.session_state.game_mode = "match"
                    st.session_state.matching_words = random.sample(st.session_state.words, min(5, len(st.session_state.words)))
                    st.rerun()
                
                if st.session_state.game_mode == "match":
                    words_list = st.session_state.matching_words
                    st.markdown("**Kelimeleri anlamlarıyla eşleştirin**")
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown("**Kelimeler:**")
                        for i, w in enumerate(words_list):
                            st.markdown(f"**{i+1}.** {w['word']}")
                    with col2:
                        st.markdown("**Anlamlar:**")
                        meanings = [w['meaning'][:50] + "..." for w in words_list]
                        random.shuffle(meanings)
                        for i, m in enumerate(meanings):
                            st.markdown(f"**{i+1}.** {m}")
                    
                    if st.button("✅ Cevapları Göster"):
                        st.success("✅ Doğru Eşleştirmeler:")
                        for w in words_list:
                            st.markdown(f"• **{w['word']}** → {w['meaning'][:80]}...")
            else:
                st.warning("📚 Min 3 kelime gerekli!")
        
        # OYUN 4: DUYGU
        with game_tabs[3]:
            st.markdown("#### 🎪 Duygu Oyunu - Hangi Duyguyla?")
            if st.session_state.words:
                if st.button("🎮 Başla", key="game_emotion"):
                    st.session_state.game_mode = "emotion"
                    st.session_state.game_index = 0
                    st.rerun()
                
                if st.session_state.game_mode == "emotion":
                    if st.session_state.game_index < len(st.session_state.words):
                        word = st.session_state.words[st.session_state.game_index]
                        st.progress((st.session_state.game_index + 1) / len(st.session_state.words))
                        st.markdown(f"### 🎪 {st.session_state.game_index + 1}/{len(st.session_state.words)}")
                        st.markdown(f"**Kelime:** {word['word']}")
                        st.markdown(f"**Anlam:** {word['meaning']}")
                        st.markdown("**Hangi duyguyla söylerdin?**")
                        
                        emotions = ["😊 Mutlu", "😢 Üzgün", "😠 Öfkeli", "😲 Şaşkın", "😴 Bıkkın"]
                        col1, col2, col3 = st.columns(3)
                        
                        for i, emotion in enumerate(emotions):
                            if i < 2:
                                with col1:
                                    if st.button(emotion, key=f"emotion_{i}"):
                                        st.session_state.game_index += 1
                                        st.rerun()
                            elif i < 4:
                                with col2:
                                    if st.button(emotion, key=f"emotion_{i}"):
                                        st.session_state.game_index += 1
                                        st.rerun()
                            else:
                                with col3:
                                    if st.button(emotion, key=f"emotion_{i}"):
                                        st.session_state.game_index += 1
                                        st.rerun()
                    else:
                        st.success(f"🎉 Oyun Tamamlandı!")
                        st.session_state.game_mode = None
            else:
                st.warning("📚 Kelime ekleyin!")
    
    # ============================================
    # İSTATİSTİKLER
    # ============================================
    with tab_stats:
        st.markdown("## 📈 İstatistikler")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("<div class='stat-card'><h3>✅ Egzersiz</h3><h2>0</h2></div>", unsafe_allow_html=True)
        with col2:
            st.markdown("<div class='stat-card'><h3>⏱️ Dakika</h3><h2>0</h2></div>", unsafe_allow_html=True)
    
    # ============================================
    # PROFIL
    # ============================================
    with tab_profile:
        st.markdown("## 👤 Profilim")
        
        user = st.session_state.current_user
        col1, col2 = st.columns([1, 3])
        
        with col1:
            st.markdown(f"## {user['name'][0].upper()}")
        with col2:
            st.markdown(f"### {user['name']}")
            st.markdown(f"📧 {user['email']}")
            st.markdown(f"📱 {user['phone']}")

st.markdown("---")
st.markdown("<div style='text-align: center; color: gray; font-size: 12px;'>🎤 Diksiyon Pro | Streamlit 2025</div>", unsafe_allow_html=True)