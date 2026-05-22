import streamlit as st
import pandas as pd
from datetime import datetime
import os

# Konfigurasi Tampilan Web Chat
st.set_page_config(page_title="Ruang Temu - Chat", page_icon="💬", layout="centered")

# Judul Utama
st.title("💬 Ruang Temu")
st.subheader("Tempat Ngobrol Seru Bareng Teman-Teman")
st.write("---")

# Menginisialisasi file database chat (CSV) jika belum ada
chat_db = "database_chat.csv"
if not os.path.exists(chat_db):
    df_awal = pd.DataFrame(columns=["waktu", "nama", "pesan"])
    df_awal.to_csv(chat_db, index=False)

# --- PANEL SAMPING: IDENTITAS USER ---
st.sidebar.header("👤 Profil Kamu")
if "nama_user" not in st.session_state:
    st.session_state["nama_user"] = ""

nama_input = st.sidebar.text_input("Masukkan nama kamu untuk mulai chat:", value=st.session_state["nama_user"])

if nama_input:
    st.session_state["nama_user"] = nama_input
    st.sidebar.success(f"Bertindak sebagai: **{st.session_state['nama_user']}**")
else:
    st.sidebar.warning("Isi nama kamu dulu di sini agar bisa mengirim pesan!")

# Tombol untuk refresh chat secara manual
if st.sidebar.button("🔄 Refresh Chat Terbaru"):
    st.rerun()

# --- PANEL UTAMA: RUANG CHAT ---
st.write("### 📜 Riwayat Obrolan")

# Membaca data chat dari CSV
try:
    df_chat = pd.read_csv(chat_db)
except:
    df_chat = pd.DataFrame(columns=["waktu", "nama", "pesan"])

# Wadah estetik untuk menampilkan bubble chat
chat_placeholder = st.container()

with chat_placeholder:
    if df_chat.empty:
        st.info("Belum ada obrolan nih. Yuk, mulai sapa teman-temanmu!")
    else:
        for index, row in df_chat.iterrows():
            # Membedakan tampilan jika pesan dikirim oleh diri sendiri
            if row["nama"] == st.session_state["nama_user"]:
                st.markdown(f"""
                <div style='text-align: right; background-color: #DCF8C6; padding: 10px; border-radius: 10px; margin: 5px 0 5px auto; max-width: 70%; color: black;'>
                    <span style='font-size: 0.8em; color: gray;'>Kamu ({row['waktu']})</span><br>
                    <b>{row['pesan']}</b>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div style='text-align: left; background-color: #F1F0F0; padding: 10px; border-radius: 10px; margin: 5px auto 5px 0; max-width: 70%; color: black;'>
                    <span style='font-size: 0.8em; color: gray;'>{row['nama']} ({row['waktu']})</span><br>
                    <b>{row['pesan']}</b>
                </div>
                """, unsafe_allow_html=True)

st.write("---")

# --- FITUR INTI: KOLOM INPUT PESAN ---
with st.form(key="kolom_chat", clear_on_submit=True):
    input_pesan = st.text_input("Ketik pesan kamu di sini...", placeholder="Halo guys...")
    tombol_kirim = st.form_submit_button(label="Kirim 🚀")

    if tombol_kirim:
        if not st.session_state["nama_user"]:
            st.error("Kamu belum mengisi nama di panel samping!")
        elif input_pesan.strip() == "":
            st.error("Pesan tidak boleh kosong!")
        else:
            waktu_sekarang = datetime.now().strftime("%H:%M")
            data_chat_baru = {
                "waktu": waktu_sekarang,
                "nama": st.session_state["nama_user"],
                "pesan": input_pesan
            }
            df_baru = pd.DataFrame([data_chat_baru])
            df_chat = pd.concat([df_chat, df_baru], ignore_index=True)
            df_chat.to_csv(chat_db, index=False)
            st.rerun()