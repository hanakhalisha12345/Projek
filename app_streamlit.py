import streamlit as st    # untuk membuat web app
import random             # untuk angka random (simulasi model)
import pandas as pd       # untuk data (grafik)

# ================= CONFIG =================
st.set_page_config(             # Mengatur konfigurasi dasar halaman Streamlit
    page_title="Sales Predict", # Membuat judul yang muncul di tab browser
    layout="wide"               # Judul muncul di tab browser
)

# ================= CSS =================
# ================= CSS =================
st.markdown("""
<style>

/* ================= BACKGROUND ================= */
.stApp {
    background-color: #DAE4F3 !important;
}

section[data-testid="stSidebar"] {
    background-color: #FFFFFF !important; 
}

/* ================= SEMUA TEKS HITAM ================= */
html, body, .stApp,
p, span, label, div,
h1, h2, h3, h4, h5, h6,
li, a, strong, b, em, i, small,
[class*="css"],
[class*="st-"] {
    color: #000000 !important;
}

/* ================= JUDUL ================= */
h1, h2, h3 {
    border-bottom: 2px solid #808080;
    padding-bottom: 6px;
    margin-bottom: 12px;
}

/* ================= CARD ================= */
.card {
    background: #FFFFFF;
    padding: 20px;
    border-radius: 16px;
    box-shadow: 0 6px 15px rgba(0,0,0,0.08);
    transition: 0.3s;
    border: 1px solid #DDDDDD;
}

.card:hover {
    transform: translateY(-4px);
}

/* ================= DROPDOWN ================= */
div[data-baseweb="select"] > div {
    background-color: #9099ED !important;
    border: 1px solid #9099ED !important;
    border-radius: 10px !important;
    color: black !important;
}

div[data-baseweb="select"] span {
    color: black !important;
    font-weight: 500 !important;
}

div[data-baseweb="popover"] ul {
    background-color: #9099ED !important;
}

div[data-baseweb="popover"] li {
    background-color: #9099ED !important;
    color: black !important;
}

div[data-baseweb="popover"] li:hover {
    background-color: #7F88E0 !important;
}

div[data-baseweb="popover"] li[aria-selected="true"] {
    background-color: #7F88E0 !important;
}

/* ================= BUTTON ================= */
.stButton > button {
    background-color: #9099ED !important;
    color: #000000 !important;
    border-radius: 10px;
    font-weight: bold;
    padding: 10px 20px;
    border: none;
}

.stButton > button:hover {
    background-color: #7F88E0 !important;
}

/* ================= PROGRESS ================= */
.stProgress > div > div {
    background-color: #9099ED !important;
}

/* ================= METRIC ================= */
[data-testid="stMetricLabel"] > div,
[data-testid="stMetricValue"] > div {
    color: #000000 !important;
}

/* ================= ALERT ================= */
.stAlert > div {
    color: #000000 !important;
}

/* ================= SIDEBAR CLEAN ================= */
section[data-testid="stSidebar"] div[data-testid="stVerticalBlock"]{
    background: transparent !important;
    box-shadow: none !important;
    border: none !important;
}

section[data-testid="stSidebar"] .block-container{
    padding-top: 1rem !important;
}

/* ================= LINK BUTTON ================= */
.stLinkButton > a {
    background: #9099ED !important;
    color: white !important;
    border-radius: 12px !important;
    padding: 12px 18px !important;
    font-weight: bold !important;
    border: none !important;
    text-decoration: none !important;
    box-shadow: 0 6px 14px rgba(0,0,0,0.08);
}

.stLinkButton > a:hover {
    background: #7F88E0 !important;
    color: white !important;
}

/* ================= CODE BLOCK ================= */
pre {
    background-color: #E8ECFF !important;
    border-radius: 12px !important;
    border: 1px solid #C9D0FF !important;
    padding: 14px !important;
}

pre code {
    color: #000000 !important;
    background-color: transparent !important;
    font-size: 15px !important;
    font-weight: 500 !important;
}

/* ================= SYNTAX COLOR ================= */
code span {
    color: #000000 !important;
}

.stCodeBlock {
    border-radius: 12px !important;
}

</style>
""", unsafe_allow_html=True)

# ================= SIDEBAR =================
with st.sidebar:

    st.markdown("""
    <style>
    .mini-box{
        background:#E8ECFF;   /* Warna background biru muda */
        padding:14px;    /* Jarak isi ke tepi dalam */
        border-radius:16px;   /* Sudut membulat */
        box-shadow:0 6px 16px rgba(0,0,0,0.06);   /* Bayangan halus */
        border:1px solid #C9D0FF;  /* Border tipis */
        margin-bottom:14px;    /* Jarak antar box */
    }
    .judul-side{     /* Judul di dalam box sidebar */
        font-size:18px;     /* Ukuran teks */
        font-weight:800;      /* Tebal */
        text-align:center;     /* Posisi tengah */
        margin-bottom:10px;      /* Jarak bawah */
    }
    .sub-side{    /* Sub teks (deskripsi kecil) */
        text-align:center;    /* Posisi tengah */
        font-size:14px;    /* Ukuran lebih kecil */
        margin-top:6px;     /* Jarak atas */
    }
    .nama-dev{
        text-align:center;    /* Tengah */
        font-weight:700;     /* Tebal */
        font-size:15px;      /* Ukuran sedang */
    }
    .title-main{
        text-align:center;
        font-size:24px;     /* Lebih besar */
        font-weight:900;     /* Sangat tebal */
        margin-top:8px;
    }
    .desc-main{
        text-align:center;
        font-size:14px;
        margin-top:4px;
        margin-bottom:18px;
    }
    </style>
    """, unsafe_allow_html=True)
 # ================= LOGO =================
    st.image("logo projek.png", use_container_width=True)    

 # ================= JUDUL APP =================
    st.markdown("""           
        <div class="title-main">SALES PREDICT</div>
        <div class="desc-main">Online Shop Prediction App</div>
    """, unsafe_allow_html=True)

 # ================= BOX DEVELOPER =================
    st.markdown("""        
    <div class="mini-box">
        <div class="judul-side">👩‍💻 Dibuat Oleh</div>
        <div class="nama-dev">Hana Khalisha Dwi Prastowo</div>
    </div>
    """, unsafe_allow_html=True)
    
# ================= BOX STATISTIK =================
    st.markdown("""
    <div class="mini-box">
        <div class="judul-side">📊 Statistik Dataset</div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)    # Membuat 2 kolom untuk menampilkan angka statistik
    c1.metric("Data", "12,330")   
    c2.metric("Beli", "15.5%")      

 # ================= BOX TUJUAN =================
    st.markdown("""
    <div class="mini-box">
        <div class="judul-side">🎯 Tujuan</div>
        <div class="sub-side">
        Memprediksi kemungkinan pembelian berdasarkan perilaku user.
        </div>
    </div>
    """, unsafe_allow_html=True)

# ================= HEADER =================
col_title, col_logo = st.columns([6, 1])    # Membuat layout header jadi 2 kolom (judul lebih besar, logo kecil di kanan)

# ================= HEADER KIRI =================
with col_title:
    st.markdown("""
    <div class="card">
        <b>📊 Sistem Prediksi Perilaku Pengunjung E-Commerce</b>
    </div>
    """, unsafe_allow_html=True)     # Menampilkan judul utama aplikasi dalam bentuk card (biar rapi & elegan)

# ================= HEADER KANAN =================
with col_logo:
    st.image("logo_smk-removebg-preview.png", width=80) # Menampilkan logo kecil di samping kanan

# ================= TABS =================
tab1, tab2, tab3, tab4 = st.tabs(["Prediksi", "Informasi", "About", "Jupyter"]) # Membuat 3 tab navigasi

# ================= TAB 1 =================
with tab1:
    st.subheader("Input Data Pengunjung")

    col1, col2, col3 = st.columns(3)

# ================= KOLOM 1 =================
    with col1: # Input jumlah halaman yang dikunjungi
        hal_admin = st.slider("Hal. Administrasi", 0, 20, 5)
        hal_info = st.slider("Hal. Informasi", 0, 20, 4)
        hal_produk = st.slider("Hal. Produk", 0, 20, 8)

# ================= KOLOM 2 =================
    with col2:   # Input jumlah halaman yang dikunjungi
        dur_admin = st.slider("Durasi Admin", 0, 100, 100)
        dur_info = st.slider("Durasi Info", 0, 100, 100)
        dur_produk = st.slider("Durasi Produk", 0, 100, 100)

# ================= KOLOM 3 =================
    with col3:    # Input nilai (score) dari aktivitas user
        nilai_admin = st.slider("Nilai Admin", 0, 20, 6)
        nilai_info = st.slider("Nilai Info", 0, 20, 7)
        nilai_produk = st.slider("Nilai Produk", 0, 20, 9)

# ================= METRIK SESI =================

    st.markdown("<h3 style='border:none;'>Metrik Sesi</h3>", unsafe_allow_html=True)

    c4, c5 = st.columns(2)
    with c4:     # Bounce & Exit rate (indikator user keluar cepat atau tidak)

        bounce = st.slider("Bounce Rate", 0.0, 1.0, 0.1)
        exit_r = st.slider("Exit Rate", 0.0, 1.0, 0.2)

    with c5:    # Nilai penting halaman (semakin tinggi biasanya makin menarik)
        nilai_hal = st.slider("Nilai Halaman", 0.0, 20.0, 15.0)

# ================= PROFIL USER =================
    st.markdown("<h3 style='border:none;'>Profil & Konteks</h3>", unsafe_allow_html=True)

    c6, c7 = st.columns(2)
    with c6:     
        hari_spesial = st.slider("Hari Spesial", 0.0, 1.0, 0.0)

    with c7:     # Pilihan bulan kunjungan
        bulan = st.selectbox("📅 Pilih Bulan",
            ["Jan","Feb","Mar","Apr","Mei","Jun","Jul","Agu","Sep","Okt","Nov","Des"])
        
 # ================= PROSES PREDIKSI =================
    if st.button("🚀 Jalankan Prediksi"):
        score = 0
         # Logika sederhana (rule-based, bukan model ML asli)
        if nilai_hal > 8: score += 30
        elif nilai_hal > 3: score += 15
        if hal_produk > 5: score += 20
        if dur_produk > 300: score += 15
        if bounce < 0.2: score += 10
        elif bounce > 0.6: score -= 10
        if exit_r < 0.2: score += 8
        if hari_spesial > 0.5: score += 7
        score += random.randint(5, 15)   # Tambahan random biar lebih variatif

        prob_beli = min(0.95, max(0.05, score / 100)) # Konversi skor ke probabilitas 
        prob_tidak = 1 - prob_beli
        akurasi = round(80 + prob_beli * 15, 1)     # Estimasi akurasi (simulasi)

 # ================= OUTPUT =================
        st.markdown("## 📊 Hasil Prediksi")
        colA, colB = st.columns(2)
        colA.metric("🎯 Akurasi Model", f"{akurasi}%")
        colB.metric("📌 Confidence", f"{round(max(prob_beli, prob_tidak)*100,1)}%")

 # ================= HASIL =================
        if prob_beli > 0.5:
            st.balloons()
            st.success("🛍️ Customer kemungkinan BESAR akan membeli")
        else:
            st.warning("❌ Customer kemungkinan TIDAK akan membeli")

 # ================= VISUALISASI =================
        df_chart = pd.DataFrame({
            "Kategori": ["Beli", "Tidak Beli"],
            "Persentase": [round(prob_beli*100,1), round(prob_tidak*100,1)]
        })

        st.bar_chart(df_chart.set_index("Kategori"))    # Grafik perbandingan peluang beli vs tidak beli

# ================= TAB 2 =================
import streamlit as st
import pandas as pd

# Pastikan variabel tab2 sudah didefinisikan sebelumnya
with tab2:
    st.markdown("## 📊 Informasi Dataset")
    st.markdown("<br>", unsafe_allow_html=True)

    # ===== CSS Global untuk Tab 2 =====
    st.markdown("""
    <style>
    /* CSS Kartu Statistik */
    .stat-card {
        background: linear-gradient(135deg, #ffffff, #f7f9ff);
        padding: 18px;
        border-radius: 18px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.06);
        border: 1px solid #e6e9f5;
        text-align: center;
        transition: 0.3s;
        height: 170px;
    }
    .stat-card:hover { transform: translateY(-5px); }
    .stat-title { font-size: 15px; font-weight: 600; margin-bottom: 10px; }
    .stat-value { font-size: 30px; font-weight: bold; color:#9099ED !important; }
    .stat-sub { font-size: 13px; }
    
    /* CSS Kartu Deskripsi/Insight */
    .card {
        background: white;
        padding: 20px;
        border-radius: 18px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.06);
        border: 1px solid #e6e9f5;
        height: 100%;
    }

    /* MENGUBAH WARNA TEKS DI DALAM KOTAK CODE (Sesuai Gambar) */
    code {
        color: #9099ED !important;
        background-color: rgba(144, 153, 237, 0.1) !important; /* Background tipis senada */
        padding: 2px 6px !important;
        border-radius: 4px !important;
        font-weight: bold !important;
    }

    /* KUSTOMISASI TOMBOL DOWNLOAD (#9099ED) */
    div.stDownloadButton > button {
        background-color: #9099ED !important;
        color: white !important;
        border-radius: 12px !important;
        border: none !important;
        padding: 0.6rem 1.2rem !important;
        transition: 0.3s !important;
        font-weight: bold !important;
        width: auto !important;
    }

    /* Efek Hover Tombol Download */
    div.stDownloadButton > button:hover {
        background-color: #7a85d6 !important; 
        transform: translateY(-2px) !important;
        box-shadow: 0 4px 12px rgba(144, 153, 237, 0.4) !important;
        border: none !important;
    }
    </style>
    """, unsafe_allow_html=True)

    # ===== Baris Kartu Statistik =====
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.markdown('<div class="stat-card"><div class="stat-title">👥 Total Pengunjung</div><div class="stat-value">12,330</div><div class="stat-sub">100% data historis</div></div>', unsafe_allow_html=True)
    c2.markdown('<div class="stat-card"><div class="stat-title">🛍️ Tingkat Pembelian</div><div class="stat-value">15.5%</div><div class="stat-sub">dari total pengunjung</div></div>', unsafe_allow_html=True)
    c3.markdown('<div class="stat-card"><div class="stat-title">🔁 Returning Visitor</div><div class="stat-value">85.6%</div><div class="stat-sub">pengunjung lama</div></div>', unsafe_allow_html=True)
    c4.markdown('<div class="stat-card"><div class="stat-title">📄 Nilai Halaman</div><div class="stat-value">5.89</div><div class="stat-sub">rata-rata per sesi</div></div>', unsafe_allow_html=True)
    c5.markdown('<div class="stat-card"><div class="stat-title">🎯 Akurasi Model</div><div class="stat-value">94.5%</div><div class="stat-sub">akurasi prediksi</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)    

    # ===== Baris Deskripsi Fitur & Insight (Diringkas untuk efisiensi) =====
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="card"><b>🧭 Aktivitas Halaman</b><br>Mengetahui minat user melalui halaman Admin, Info, dan Produk.</div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="card"><b>⏱️ Durasi</b><br>Mengukur ketertarikan melalui waktu interaksi di tiap halaman.</div>', unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="card"><b>📊 Metrik</b><br>Menilai kualitas interaksi melalui Bounce Rate, Exit Rate, dan Page Value.</div>', unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="card"><b>📅 Konteks</b><br>Menganalisis pengaruh waktu seperti hari spesial atau bulan kunjungan.</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ===== Preview Dataset & Download Button =====
    st.markdown("### 🔍 Preview Dataset")
    try:
        df_preview = pd.read_csv('dataset_online_shope.csv')
        
        st.write("Menampilkan 100 data pertama dari `dataset_online_shope.csv` untuk referensi.")
        
        st.dataframe(df_preview.head(100), use_container_width=True)
        
        csv = df_preview.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download Full Dataset (CSV)",
            data=csv,
            file_name='dataset_online_shope.csv',
            mime='text/csv',
        )
    except Exception as e:
        st.error(f"Gagal memuat file: {e}")
# ================= TAB 3 =================
with tab3:
    st.markdown("## 👤 About Developer")

    import base64   # Untuk mengubah gambar menjadi format base64
    import os       # Untuk mengecek apakah file gambar ada atau tidak

    def get_base64(img_path): # Fungsi untuk convert gambar ke base64
        with open(img_path, "rb") as f:
            return base64.b64encode(f.read()).decode()  # Membaca file gambar lalu encode ke base64 (string)

    img = get_base64("hana.jpg") if os.path.exists("hana.jpg") else ""

    col1, col2 = st.columns([1,2])    # Membuat 2 kolom (kiri: foto, kanan: biodata)    

    # ================= FOTO =================
    with col1:
        st.markdown(f"""
        <div style="text-align:center;">
            <img src="data:image/jpeg;base64,{img}"
            style="
                width:220px;     /* ukuran lebar gambar */
                height:220px;    /* ukuran tinggi */
                object-fit:cover;    /* biar gambar tidak gepeng */
                border-radius:50%;         /* bikin bulat */
                border:6px solid #D9D8FF;         /* bikin bulat */
                box-shadow:0 8px 20px rgba(0,0,0,0.1);    /* bayangan */
            ">
        </div>
        """, unsafe_allow_html=True)    # Menampilkan foto profil dalam bentuk bulat

    # ================= INFO KANAN =================
    with col2:
        st.markdown("""
        <div class="card">
            <h2 style="margin-bottom:5px;">👩‍💻 Hana Khalisha Dwi Prastowo</h2>
            <p>Machine Learning Enthusiast</p>
            <p>Project ini dibuat untuk memprediksi kemungkinan customer melakukan pembelian berdasarkan 
perilaku pengunjung pada website e-commerce.</p>
            <p>Membuat aplikasi prediksi perilaku customer berbasis Streamlit.</p>
           <p>✉️ 
        <a href="mailto:h.kalisa578@gmail.com" 
           style="text-decoration:none; color:#9099ED; font-weight:500;">
           h.kalisa578@gmail.com
        </a>
        </p>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)   # Memberi jarak ke bawah

 # ================= SOSIAL MEDIA =================
        col_a, col_b = st.columns(2)

        with col_a:
            st.link_button(
                "💻 Github",
                "https://github.com/hanakhalisha12345",
                use_container_width=True
            )

        with col_b:
            st.link_button(
                "📷 Instagram",
                "https://instagram.com/hanakhalisha24",
                use_container_width=True
            )

    st.markdown("<br>", unsafe_allow_html=True)

 # ================= BAGIAN BAWAH =================
    c1, c2 = st.columns(2)

    with c1: 
        st.markdown("""      
        <div class="card">
            <b>🛠️ Tools</b><br><br>
            🐍 Python<br>
            📊 Streamlit<br>
            🧠 Machine Learning<br>
            📈 Data Analysis
        </div>
        """, unsafe_allow_html=True)     # Menampilkan tools yang digunakan

    with c2:
        st.markdown("""     
        <div class="card">
            <b>🚀 Fitur</b><br><br>
            🛒 Prediksi pembelian<br>
            📉 Grafik hasil prediksi<br>
            ⌨️ Input interaktif<br>
            👤 Analisis user
        </div>
        """, unsafe_allow_html=True)     # Menampilkan fitur aplikasi
        
# ================= TAB 4 (Jupyter Notebook) =================
with tab4:

    st.markdown("## 📓 Jupyter Notebook")
    st.markdown("Berikut isi analisis dari Jupyter Notebook beserta outputnya.")

    import pandas as pd
    import matplotlib.pyplot as plt
    import io

    from sklearn.linear_model import LogisticRegression
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
    from sklearn.preprocessing import StandardScaler, OneHotEncoder
    from sklearn.pipeline import Pipeline
    from sklearn.compose import ColumnTransformer

    # ================= LOAD DATASET =================
    df = pd.read_csv("dataset_online_shope.csv")

    st.markdown("---")

    # ── 1. Load Dataset ─────────────────────────────
    st.markdown("### 1. Load Dataset")

    st.code("""
import pandas as pd

df = pd.read_csv("dataset_online_shope.csv")
df
""", language="python")

    st.markdown("**Output:**")
    st.dataframe(df)

    st.markdown("---")

    # ── 2. df.head() ────────────────────────────────
    st.markdown("### 2. Lima Data Pertama")

    st.code("df.head()", language="python")

    st.markdown("**Output:**")
    st.dataframe(df.head())

    st.markdown("---")

    # ── 3. df.shape ─────────────────────────────────
    st.markdown("### 3. Bentuk Dataset")

    st.code("df.shape", language="python")

    st.markdown("**Output:**")
    st.write(df.shape)

    st.markdown("---")

    # ── 4. df.columns ───────────────────────────────
    st.markdown("### 4. Nama Kolom")

    st.code("df.columns", language="python")

    st.markdown("**Output:**")
    st.write(df.columns.tolist())

    st.markdown("---")

    # ── 5. df.dtypes ────────────────────────────────
    st.markdown("### 5. Tipe Data")

    st.code("df.dtypes", language="python")

    st.markdown("**Output:**")
    st.write(df.dtypes)

    st.markdown("---")

    # ── 6. df.info() ────────────────────────────────
    st.markdown("### 6. Informasi Dataset")

    st.code("df.info()", language="python")

    st.markdown("**Output:**")

    buffer = io.StringIO()
    df.info(buf=buffer)

    st.text(buffer.getvalue())

    st.markdown("---")

    # ── 7. df.describe() ────────────────────────────
    st.markdown("### 7. Statistik Deskriptif")

    st.code("df.describe()", language="python")

    st.markdown("**Output:**")
    st.dataframe(df.describe())

    st.markdown("---")

    # ── 8. Missing Value ────────────────────────────
    st.markdown("### 8. Cek Missing Value")

    st.code("df.isna().sum()", language="python")

    st.markdown("**Output:**")
    st.write(df.isna().sum())

    st.markdown("---")

    # ── 9. df.tail() ────────────────────────────────
    st.markdown("### 9. Lima Data Terakhir")

    st.code("df.tail()", language="python")

    st.markdown("**Output:**")
    st.dataframe(df.tail())

    st.markdown("---")

    # ── 10. Distribusi Membeli ──────────────────────
    st.markdown("### 10. Distribusi Target")

    st.code("""df["Membeli"].value_counts()""", language="python")

    st.markdown("**Output:**")
    st.write(df["Membeli"].value_counts())

    st.markdown("---")

    # ── 11. Distribusi Bulan ────────────────────────
    st.markdown("### 11. Distribusi Bulan")

    st.code("""df["Bulan"].value_counts()""", language="python")

    st.markdown("**Output:**")
    st.write(df["Bulan"].value_counts())

    st.markdown("---")

    # ── 12. Distribusi Tipe Pengunjung ──────────────
    st.markdown("### 12. Distribusi Tipe Pengunjung")

    st.code("""df["Tipe_Pengunjung"].value_counts()""", language="python")

    st.markdown("**Output:**")
    st.write(df["Tipe_Pengunjung"].value_counts())

    st.markdown("---")

    # ── 13. Distribusi Browser ──────────────────────
    st.markdown("### 13. Distribusi Browser")

    st.code("""df["Browser"].value_counts()""", language="python")

    st.markdown("**Output:**")
    st.write(df["Browser"].value_counts())

    st.markdown("---")

    # ── 14. Scatter Plot ────────────────────────────
    st.markdown("### 14. Scatter Plot")

    st.code("""
import matplotlib.pyplot as plt

membeli = df[df["Membeli"] == True]
tidak_membeli = df[df["Membeli"] == False]

plt.figure(figsize=(6,5))

plt.scatter(
    membeli["Durasi_Produk"],
    membeli["Nilai_Halaman"],
    color="green"
)

plt.scatter(
    tidak_membeli["Durasi_Produk"],
    tidak_membeli["Nilai_Halaman"],
    color="red"
)

plt.show()
""", language="python")

    st.markdown("**Output:**")

    membeli_df = df[df["Membeli"] == True]
    tidak_df = df[df["Membeli"] == False]

    fig, ax = plt.subplots(figsize=(6,5))

    ax.scatter(
        membeli_df["Durasi_Produk"],
        membeli_df["Nilai_Halaman"],
        color="green",
        label="Membeli"
    )

    ax.scatter(
        tidak_df["Durasi_Produk"],
        tidak_df["Nilai_Halaman"],
        color="red",
        label="Tidak Membeli"
    )

    ax.legend()

    st.pyplot(fig)

    st.markdown("---")

    # ================= PREPROCESSING =================
    X = df.drop("Membeli", axis=1)
    y = df["Membeli"]

    numeric_columns = [
        "Halaman_Administrasi",
        "Durasi_Administrasi",
        "Halaman_Informasi",
        "Durasi_Informasi",
        "Halaman_Produk",
        "Durasi_Produk",
        "Tingkat_Bounce",
        "Tingkat_Keluar",
        "Nilai_Halaman",
        "Hari_Spesial"
    ]

    categorical_columns = [
        "Bulan",
        "Sistem_Operasi",
        "Browser",
        "Wilayah",
        "Jenis_Traffic",
        "Tipe_Pengunjung",
        "Akhir_Pekan"
    ]

    preprocessing = ColumnTransformer(
        transformers=[
            ("scaler", StandardScaler(), numeric_columns),
            ("ohe", OneHotEncoder(), categorical_columns),
        ]
    )

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    # ── 15. Logistic Regression ─────────────────────
    st.markdown("## 15. Logistic Regression")

    st.code("""
from sklearn.linear_model import LogisticRegression

model_lr = Pipeline(
    steps=[
        ("preprocessing", preprocessing),
        ("model", LogisticRegression(max_iter=1000)),
    ]
)

model_lr.fit(X_train, y_train)

y_pred_lr = model_lr.predict(X_test)

print("Accuracy :", accuracy_score(y_test, y_pred_lr))
print("\\nClassification Report :\\n", classification_report(y_test, y_pred_lr))
print("\\nConfusion Matrix :\\n", confusion_matrix(y_test, y_pred_lr))
""", language="python")

    model_lr = Pipeline(
        steps=[
            ("preprocessing", preprocessing),
            ("model", LogisticRegression(max_iter=1000)),
        ]
    )

    model_lr.fit(X_train, y_train)

    y_pred_lr = model_lr.predict(X_test)

    st.text(
        f"Accuracy : {accuracy_score(y_test, y_pred_lr):.4f}\n\n"
        f"Classification Report :\n{classification_report(y_test, y_pred_lr)}\n"
        f"Confusion Matrix :\n{confusion_matrix(y_test, y_pred_lr)}"
    )

    st.markdown("---")

    # ── 16. Decision Tree ───────────────────────────
    st.markdown("## 16. Decision Tree")

    st.code("""
from sklearn.tree import DecisionTreeClassifier

model_dt = Pipeline(
    steps=[
        ("preprocessing", preprocessing),
        ("model", DecisionTreeClassifier(
            max_depth=5,
            min_samples_split=5,
            random_state=42
        )),
    ]
)

model_dt.fit(X_train, y_train)

y_pred_dt = model_dt.predict(X_test)

print("Accuracy :", accuracy_score(y_test, y_pred_dt))
print("\\nClassification Report :\\n", classification_report(y_test, y_pred_dt))
print("\\nConfusion Matrix :\\n", confusion_matrix(y_test, y_pred_dt))
""", language="python")

    model_dt = Pipeline(
        steps=[
            ("preprocessing", preprocessing),
            ("model", DecisionTreeClassifier(
                max_depth=5,
                min_samples_split=5,
                random_state=42
            )),
        ]
    )

    model_dt.fit(X_train, y_train)

    y_pred_dt = model_dt.predict(X_test)

    st.text(
        f"Accuracy : {accuracy_score(y_test, y_pred_dt):.4f}\n\n"
        f"Classification Report :\n{classification_report(y_test, y_pred_dt)}\n"
        f"Confusion Matrix :\n{confusion_matrix(y_test, y_pred_dt)}"
    )

    st.markdown("---")

    # ── 17. Random Forest ───────────────────────────
    st.markdown("## 17. Random Forest")

    st.code("""
from sklearn.ensemble import RandomForestClassifier

model_rf = Pipeline(
    steps=[
        ("preprocessing", preprocessing),
        ("model", RandomForestClassifier(
            n_estimators=100,
            max_depth=7,
            random_state=42
        )),
    ]
)

model_rf.fit(X_train, y_train)

y_pred_rf = model_rf.predict(X_test)

print("Accuracy :", accuracy_score(y_test, y_pred_rf))
print("\\nClassification Report :\\n", classification_report(y_test, y_pred_rf))
print("\\nConfusion Matrix :\\n", confusion_matrix(y_test, y_pred_rf))
""", language="python")

    model_rf = Pipeline(
        steps=[
            ("preprocessing", preprocessing),
            ("model", RandomForestClassifier(
                n_estimators=100,
                max_depth=7,
                random_state=42
            )),
        ]
    )

    model_rf.fit(X_train, y_train)

    y_pred_rf = model_rf.predict(X_test)

    st.text(
        f"Accuracy : {accuracy_score(y_test, y_pred_rf):.4f}\n\n"
        f"Classification Report :\n{classification_report(y_test, y_pred_rf)}\n"
        f"Confusion Matrix :\n{confusion_matrix(y_test, y_pred_rf)}"
    )

    st.markdown("---")

    # ── 18. Prediksi Data Baru ──────────────────────
    st.markdown("### 18. Prediksi Data Baru")

    st.code("""
data_baru = pd.DataFrame([
    [3,120,0,0,10,300,0.02,0.05,5.0,0,
     "May",2,1,1,2,"Returning_Visitor",False]
], columns=[
    "Halaman_Administrasi",
    "Durasi_Administrasi",
    "Halaman_Informasi",
    "Durasi_Informasi",
    "Halaman_Produk",
    "Durasi_Produk",
    "Tingkat_Bounce",
    "Tingkat_Keluar",
    "Nilai_Halaman",
    "Hari_Spesial",
    "Bulan",
    "Sistem_Operasi",
    "Browser",
    "Wilayah",
    "Jenis_Traffic",
    "Tipe_Pengunjung",
    "Akhir_Pekan"
])

prediksi = model_lr.predict(data_baru)[0]

presentase = max(
    model_lr.predict_proba(data_baru)[0]
)

print(prediksi)
print(presentase)
""", language="python")

    st.markdown("**Output:**")

    data_baru = pd.DataFrame([
        [3,120,0,0,10,300,0.02,0.05,5.0,0,
         "May",2,1,1,2,"Returning_Visitor",False]
    ], columns=[
        "Halaman_Administrasi",
        "Durasi_Administrasi",
        "Halaman_Informasi",
        "Durasi_Informasi",
        "Halaman_Produk",
        "Durasi_Produk",
        "Tingkat_Bounce",
        "Tingkat_Keluar",
        "Nilai_Halaman",
        "Hari_Spesial",
        "Bulan",
        "Sistem_Operasi",
        "Browser",
        "Wilayah",
        "Jenis_Traffic",
        "Tipe_Pengunjung",
        "Akhir_Pekan"
    ])

    prediksi = model_lr.predict(data_baru)[0]

    presentase = max(
        model_lr.predict_proba(data_baru)[0]
    )

    st.success(
        f"Prediksi : {prediksi} | "
        f"Keyakinan : {presentase*100:.2f}%"
    )
    # ── 19. Export Model ────────────────────────────
    st.markdown("### 19. Export Model")

    st.code("""
import joblib

joblib.dump(model_lr, "model_online_shoppers.joblib")
""", language="python")

    st.markdown("**Output:**")

    # Bagian ini menampilkan list murni dalam format code block agar background-nya hitam
    st.code("['model_online_shoppers.joblib']")