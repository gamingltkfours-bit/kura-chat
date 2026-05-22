import streamlit as st
import pandas as pd
from datetime import datetime
import os
# Import alat auto-refresh agar chat masuk otomatis tanpa perlu ditarik/refresh manual
from streamlit_autorefresh import st_autorefresh

# 1. SETTING HALAMAN & REFRESH OTOMATIS (3 DETIK)
st.set_page_config(page_title="Faril IT - Kura Chat", page_icon="💬", layout="wide")
st_autorefresh(interval=3000, key="wa_ultra_refresh")

# 2. CSS ULTRA KUSTOM: Mengubah Total Menjadi WhatsApp Web Asli
st.markdown("""
    <style>
    /* Menyembunyikan elemen bawaan Streamlit agar bersih */
    #sidebar-links, [data-testid="stHeader"], footer, [data-testid="stSidebar"] {display: none !important;}
    
    /* Background Utama dengan Pola Wallpaper WA */
    .stApp {
        background-color: #0b141a;
        background-image: url('https://user-images.githubusercontent.com/15075759/28719144-86dc0f70-73b1-11e7-911d-60d70fcded21.png');
        background-repeat: repeat;
        background-blend-mode: overlay;
        opacity: 0.95;
    }
    
    /* Header Chat Atas */
    .wa-top-bar {
        background-color: #202c33;
        padding: 10px 20px;
        margin: -60px -20px 20px -20px;
        display: flex;
        align-items: center;
        border-bottom: 1px solid #222e35;
    }
    .avatar-grup {
        width: 40px;
        height: 40px;
        background-color: #00a884;
        border-radius: 50%;
        display: flex;
        justify-content: center;
        align-items: center;
        font-size: 20px;
        color: white;
        margin-right: 15px;
    }
    
    /* Wadah Baris Chat Flexbox */
    .wa-row-kanan {
        display: flex;
        justify-content: flex-end;
        width: 100%;
        margin: 6px 0;
    }
    .wa-row-kiri {
        display: flex;
        justify-content: flex-start;
        width: 100%;
        margin: 6px 0;
    }
    
    /* Bubble Chat Kanan (Diri Sendiri) */
    .b-anda {
        background-color: #005c4b !important;
        color: #e9edef !important;
        padding: 8px 12px !important;
        border-radius: 8px 0px 8px 8px !important;
        box-shadow: 0 1px 0.5px rgba(0,0,0,0.13) !important;
        max-width: 75%;
        text-align: left;
    }
    
    /* Bubble Chat Kiri (Teman) */
    .b-teman {
        background-color: #202c33 !important;
        color: #e9edef !important;
        padding: 8px 12px !important;
        border-radius: 0px 8px 8px 8px !important;
        box-shadow: 0 1px 0.5px rgba(0,0,0,0.13) !important;
        max-width: 75%;
        text-align: left;
    }
    
    /* Detail Teks */
    .nama-teman { color: #53bdeb; font-size: 0.8em; font-weight: bold; display: block; margin-bottom: 3px; }
    .pesan-teks { font-size: 0.95em; word-wrap: break-word; }
    .waktu-teks { font-size: 0.65em; color: #8696a0; float: right; margin-top: 5px; margin-left: 8px; }
    .centang-wa { color: #53bdeb; margin-left: 3px; font-weight: bold; }
    
    /* Kotak Input Nama */
    .stTextInput input {
        background-color: #202c33 !important;
        color: white !important;
        border: 1px solid #3b4a54 !important;
        border-radius: 8px !important;
    }

    /* Tombol Hapus Chat Merah Custom */
    div.stButton > button {
        background-color: #ea0038 !important;
        color: white !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 6px 15px !important;
        font-weight: bold !important;
        margin-top: 28px;
        width: 100%;
    }
    div.stButton > button:hover {
        background-color: #c0002e !important;
    }
    </style>
""", unsafe_allow_html=True)

# 3. DATABASE CHAT
chat_db = "database_chat.csv"
if not os.path.exists(chat_db):
    pd.DataFrame(columns=["waktu", "nama", "pesan"]).to_csv(chat_db, index=False)

def muat_chat():
    try: return pd.read_csv(chat_db).to_dict(orient="records")
    except: return []

riwayat_chat = muat_chat()

# 4. ATAS CHAT BAR (HEADER GRUP)
st.markdown("""
    <div class='wa-top-bar'>
        <div class='avatar-grup'>👥</div>
        <div>
            <h3 style='color: white; margin: 0; font-size: 1.1em;'>KURA CHAT GROUP</h3>
            <p style='color: #8696a0; margin: 0; font-size: 0.75em;'>Online (Terbuka untuk Umum)</p>
        </div>
    </div>
""", unsafe_allow_html=True)

# 5. INPUT NAMA & TOMBOL HAPUS (Berjejer Sebelahan)
kolom_kiri, kolom_kanan = st.columns([3, 1])

with kolom_kiri:
    if "nama_user" not in st.session_state:
        st.session_state["nama_user"] = ""
    nama_input = st.text_input("👤 Masukkan nama kamu:", value=st.session_state["nama_user"], placeholder="Contoh: Faril")
    if nama_input:
        st.session_state["nama_user"] = nama_input.strip()
    else:
        st.markdown("<p style='color: #ea0038; font-size:0.9em;'>⚠️ Isi nama dulu agar bisa kirim chat!</p>", unsafe_allow_html=True)

with kolom_kanan:
    tombol_hapus = st.button("🗑️ Kosongkan Chat")
    if tombol_hapus:
        pd.DataFrame(columns=["waktu", "nama", "pesan"]).to_csv(chat_db, index=False)
        st.rerun()

if st.session_state["nama_user"]:
    st.markdown(f"<p style='color: #00a884; font-size:0.9em; margin-top: -10px;'>● Kamu aktif sebagai: <b>{st.session_state['nama_user']}</b></p>", unsafe_allow_html=True)

st.write("---")

# 6. AREA TAMPILAN CHAT UTAMA
chat_container = st.container()
with chat_container:
    if not riwayat_chat:
        st.markdown("<p style='color: #8696a0; text-align: center; margin-top: 50px;'>Belum ada obrolan. Sapa teman-temanmu di bawah!</p>", unsafe_allow_html=True)
    else:
        for chat in riwayat_chat:
            pengirim = str(chat["nama"]).strip()
            
            if pengirim.lower() == st.session_state["nama_user"].lower():
                st.markdown(f"""
                <div class='wa-row-kanan'>
                    <div class='b-anda'>
                        <span class='pesan-teks'>{chat['pesan']}</span>
                        <span class='waktu-teks'>{chat['waktu']}<span class='centang-wa'> ✓✓</span></span>
                    </div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class='wa-row-kiri'>
                    <div class='b-teman'>
                        <span class='nama-teman'>{pengirim}</span>
                        <span class='pesan-teks'>{chat['pesan']}</span>
                        <span class='waktu-teks'>{chat['waktu']}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

# 7. INPUT CHAT BAGIAN BAWAH
input_pesan = st.chat_input("Ketik pesan di sini...")

if input_pesan:
    if not st.session_state["nama_user"]:
        st.error("Wajib isi nama dulu di atas!")
    elif input_pesan.strip() != "":
        waktu_sekarang = datetime.now().strftime("%H:%M")
        data_baru = {"waktu": waktu_sekarang, "nama": st.session_state["nama_user"], "pesan": input_pesan.strip()}
        
        df_baru = pd.DataFrame([data_baru])
        df_baru.to_csv(chat_db, mode='a', header=not os.path.exists(chat_db), index=False)
        st.rerun()