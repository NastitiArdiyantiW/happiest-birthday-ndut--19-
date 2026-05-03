import streamlit as st
from PIL import Image, ImageOps
import base64

# 1. Konfigurasi Halaman
st.set_page_config(page_title="Happy Birthday Mas!", page_icon="❤️")

import base64

if 'status' not in st.session_state:
    st.session_state.status = 'halaman_awal'
if 'balon_awal_done' not in st.session_state:
    st.session_state.balon_awal_done = False
if 'balon_akhir_done' not in st.session_state:
    st.session_state.balon_akhir_done = False

# Fungsi untuk memproses gambar background
def get_base64(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

def set_background(png_file):
    bin_str = get_base64(png_file)
    page_bg_img = '''
    <style>
    .stApp {
    background-image: url("data:image/png;base64,%s");
    background-size: cover;
    background-attachment: fixed;
    }
    </style>
    ''' % bin_str
    st.markdown(page_bg_img, unsafe_allow_html=True)

# Panggil fungsinya (ganti 'bg.jpg' dengan nama file fotomu)
# Pastikan file fotonya ada di folder yang sama ya!
try:
    set_background('bg1.jpg')
except:
    pass

# 2. Header & Musik (Opsional: Kamu bisa upload file mp3 ke folder yang sama)
if not st.session_state.balon_awal_done:
    st.balloons()
    st.session_state.balon_awal_done = True
st.title("🎉 Happy Birthday, Mas! 🎂")
#st.balloons() # Efek balon terbang saat web dibuka

# 3. Pesan Pembuka
st.write(f"""
HAWOOOO Mass,
Selamat ulang tahun yang ke-19! Ini another surprisee, xixixi mamaff ya kalau hasilnya kurang maksimal. 
SELAMAT MENONTONN, AWOFUUUU! ❤️
""")

# 4. Galeri Foto (Gunakan foto-foto kalian)
st.subheader("📸 Ini secuil foto - foto kita")
col1, col2 = st.columns(2)

def load_fixed_image(image_path):
    img = Image.open(image_path)
    # Ini kuncinya: memaksa Python baca posisi yang bener
    fixed_img = ImageOps.exif_transpose(img) 
    return fixed_img

with col1:
    # Ganti 'foto1.jpg' dengan nama file fotomu
    st.image("hbd1.jpeg", caption="Ini foto kita pas larii") 
    st.image("hbd2.jpg", caption="Ini pertama kalinya kita makan di luar pakai seragam")
    st.image("hbd5.jpeg", caption="LUCU SEDUNIAAA FOTONYA") 

with col2:
    st.image("hbd3.jpg", caption="FOTO WISJUR TERLUCUUU!")
    st.image("hbd4.jpg", caption="Hi, ini kita jadi content creator")
    st.image("hbd6.jpg", caption="duh lucu buangett, pengen lagii")
    st.image("hbd7.jpg", caption="INI FOTO FAV PAS FOTO STUDIOOOOOOOO")

# 5. Pesan Romantis (Gunakan fitur expander biar sweet)
with st.expander("sini mass pencet buat buka pesannya"):
    st.write("""
    Hawo mas.. selamat ulang tahun yaa. Happy last tennager, mamasii ya sudah selalu menjadi 24/7 adek, 
    adek selalu bangga sama kamu mas, kamu bukan cuma sebagai pacarku, tapi semuanyaa, 
    semoga di umur ini kamu selalu menjalaninya dengan aku, selalu diberikan kebahagiaan, kelancaran dan dimudahkan ya setiap kegiatannya.
    Semoga kamu selalu diselimuti keberuntungan yaa, aku selalu mendukung kamuuu asalkan itu hal positif dan tidak bertolak belakang dengan kitaa
    Aku juga mau ngucapin makasih ya sudah hadir dan memberi banyak warna di hidup adek, adek selalu bangga punya kamu dan hidup bareng kamu masss, 
    semoga kita bisa merayakan ulang tahun selanjutnya secara bersama - sama terus, ayo rayakan hal hal kecil secara bersamaaa. 
    
    aamiin...
    awofuu selalu sayangg! 💖
    with love -Asti
    """)

# 6. Penutup dengan Tombol Interaktif
# 6. Bagian Interaktif (Efek Ganti Konten / Slide)
st.divider() 

# Inisialisasi state agar tidak error saat pertama kali dibuka
if 'status' not in st.session_state:
    st.session_state.status = 'halaman_awal'

# Logika Perpindahan Slide
if st.session_state.status == 'halaman_awal':
    st.write("### Mas, INIIII BACA PESANNYAA...")
    if st.button("Pencettt sini mass"):
        st.session_state.status = 'halaman_akhir'
        st.rerun() # Ini perintah buat refresh halaman ke slide berikutnya

else:
    # Tampilan Slide Baru (Setelah dipencet)
    if not st.session_state.balon_akhir_done:
        st.balloons()
        st.session_state.balon_akhir_done = True
    st.success("## HEPII BIRTHDAYY MBRUTTTT! 🎉")
    st.write("""
    Gimana surprisenya? Semoga suka ya mas! 
    Mamasii ya sudah selalu menjadi 24/7 adek. 
    Jangan lupaa senang sama surprise lainnya jugaaa. 
    
    Awofuu selalu sayangg! 🐍❤️
    """)
    
    if st.button("Kembali ke awal"):
        st.session_state.status = 'halaman_awal'
        st.session_state.balon_akhir_done = False
        st.rerun()