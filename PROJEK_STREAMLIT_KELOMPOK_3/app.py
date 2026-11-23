import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(
    page_title="EDA Inventori Kendaraan",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=DM+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}

[data-testid="stAppViewContainer"],
[data-testid="stMain"],
[data-testid="stHeader"] {
    background-color: #F0F2F6 !important;
    color: #111827 !important;
}

[data-testid="stSidebar"] {
    background-color: #111827 !important;
    border-right: 1px solid #1F2937 !important;
}

.sidebar-brand {
    padding: 0 0 1.25rem 0;
    border-bottom: 1px solid #1F2937;
    margin-bottom: 1.5rem;
}
.sidebar-brand .brand-title {
    font-size: 0.9rem;
    font-weight: 700;
    color: #F9FAFB !important;
    line-height: 1.3;
    margin: 0;
}
.sidebar-brand .brand-sub {
    font-size: 0.72rem;
    color: #6B7280 !important;
    margin: 0.15rem 0 0;
    line-height: 1.4;
}

.filter-label {
    font-size: 0.65rem;
    font-weight: 600;
    color: #4B5563 !important;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin: 0 0 0.75rem 0;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #D1D5DB !important;
    font-size: 0.82rem !important;
}

[data-testid="stSidebar"] [data-baseweb="select"] > div {
    background-color: #1F2937 !important;
    border: 1px solid #374151 !important;
    border-radius: 6px !important;
    color: #F9FAFB !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] input {
    color: #F9FAFB !important;
}
[data-testid="stSidebar"] [data-baseweb="select"] svg {
    fill: #6B7280 !important;
}

[data-testid="stSidebar"] [data-baseweb="tag"] {
    background-color: #1D4ED8 !important;
    border: none !important;
    border-radius: 4px !important;
    color: #EFF6FF !important;
}
[data-testid="stSidebar"] [data-baseweb="tag"] span,
[data-testid="stSidebar"] [data-baseweb="tag"] svg {
    color: #EFF6FF !important;
    fill: #EFF6FF !important;
}

[data-testid="stSidebar"] [data-baseweb="slider"] [role="slider"] {
    background-color: #3B82F6 !important;
    border: 2px solid #111827 !important;
}
[data-testid="stSidebar"] [data-baseweb="slider"] > div > div > div:nth-child(2) {
    background-color: #3B82F6 !important;
}
[data-testid="stSidebar"] [data-testid="stThumbValue"],
[data-testid="stSidebar"] [data-testid="stSliderTickBarMin"],
[data-testid="stSidebar"] [data-testid="stSliderTickBarMax"] {
    color: #9CA3AF !important;
    background-color: transparent !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.7rem !important;
}

.sidebar-footer {
    font-size: 0.68rem;
    color: #374151 !important;
    line-height: 1.6;
    padding-top: 1rem;
    border-top: 1px solid #1F2937;
    margin-top: 1.5rem;
}

[data-baseweb="popover"],
[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E5E7EB !important;
    box-shadow: 0 4px 16px rgba(0,0,0,0.12) !important;
}
[data-baseweb="menu"] li { color: #111827 !important; }
[data-baseweb="menu"] li:hover { background-color: #EFF6FF !important; }

.page-header {
    background: linear-gradient(120deg, #1E3A5F 0%, #1D4ED8 60%, #2563EB 100%);
    border-radius: 10px;
    padding: 1.4rem 1.75rem;
    margin-bottom: 1.5rem;
    line-height: 1;
}
.page-header-title {
    font-size: 1.25rem !important;
    font-weight: 700 !important;
    color: #FFFFFF !important;
    margin: 0 0 0.4rem 0 !important;
    padding: 0 !important;
    line-height: 1.3 !important;
    display: block;
}
.page-header-sub {
    font-size: 0.78rem !important;
    color: #BFDBFE !important;
    margin: 0 !important;
    padding: 0 !important;
    line-height: 1.4 !important;
    display: block;
}

[data-testid="stHorizontalBlock"]:has([data-testid="stMetric"]) {
    align-items: stretch !important;
}
[data-testid="stHorizontalBlock"]:has([data-testid="stMetric"]) > [data-testid="stColumn"] > div,
[data-testid="stHorizontalBlock"]:has([data-testid="stMetric"]) [data-testid="stVerticalBlock"],
[data-testid="stHorizontalBlock"]:has([data-testid="stMetric"]) [data-testid="stElementContainer"] {
    height: 100% !important;
}

[data-testid="stMetric"] {
    background: #FFFFFF !important;
    padding: 1rem 1.25rem 0.9rem !important;
    border-radius: 8px !important;
    border: 1px solid #E5E7EB !important;
    border-top: 3px solid #3B82F6 !important;
    box-shadow: none !important;
    height: 100% !important;
    min-height: 112px !important;
    box-sizing: border-box !important;
}
[data-testid="stMetric"] label {
    font-size: 0.7rem !important;
    font-weight: 600 !important;
    color: #6B7280 !important;
    text-transform: uppercase !important;
    letter-spacing: 0.05em !important;
}
[data-testid="stMetric"] [data-testid="stMetricValue"] {
    font-size: 1.75rem !important;
    font-weight: 700 !important;
    color: #111827 !important;
    font-family: 'DM Mono', monospace !important;
}
[data-testid="stMetric"] [data-testid="stMetricDelta"] {
    font-size: 0.72rem !important;
}

[data-testid="stHorizontalBlock"]:has([data-testid="stMetric"]) > [data-testid="stColumn"]:nth-child(3) [data-testid="stMetric"] {
    border-top-color: #10B981 !important;
}
[data-testid="stHorizontalBlock"]:has([data-testid="stMetric"]) > [data-testid="stColumn"]:nth-child(4) [data-testid="stMetric"] {
    border-top-color: #F59E0B !important;
}
[data-testid="stHorizontalBlock"]:has([data-testid="stMetric"]) > [data-testid="stColumn"]:nth-child(5) [data-testid="stMetric"] {
    border-top-color: #EF4444 !important;
}

[data-testid="stTabs"] [data-baseweb="tab-list"] {
    background-color: transparent !important;
    border-bottom: 2px solid #E5E7EB !important;
    padding: 0;
    gap: 0;
}
[data-testid="stTabs"] [data-baseweb="tab"] {
    background-color: transparent !important;
    font-size: 0.82rem;
    font-weight: 500;
    color: #6B7280 !important;
    padding: 0.6rem 1.1rem;
    border-radius: 0 !important;
    border-bottom: 2px solid transparent;
    margin-bottom: -2px;
}
[data-testid="stTabs"] [aria-selected="true"] {
    background-color: transparent !important;
    color: #1D4ED8 !important;
    font-weight: 600;
    border-bottom: 2px solid #1D4ED8 !important;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 8px !important;
    padding: 1rem 1.1rem 0.75rem !important;
    box-shadow: none !important;
    margin-bottom: 0.75rem;
}
.chart-header {
    margin-bottom: 0.65rem;
    padding-bottom: 0.6rem;
    border-bottom: 1px solid #F3F4F6;
    min-height: 3.35rem;
}
.chart-title {
    font-size: 0.88rem;
    font-weight: 600;
    color: #111827 !important;
    line-height: 1.35;
    margin-bottom: 0.2rem;
}
.chart-question {
    font-size: 0.75rem;
    color: #9CA3AF !important;
    line-height: 1.4;
}

.section-header {
    display: flex;
    align-items: baseline;
    gap: 0.75rem;
    margin-bottom: 0.4rem;
}
.section-header h4 {
    font-size: 0.95rem;
    font-weight: 600;
    color: #111827 !important;
    margin: 0;
}
.section-tag {
    font-size: 0.68rem;
    font-weight: 500;
    color: #3B82F6 !important;
    background: #EFF6FF;
    border-radius: 4px;
    padding: 0.1rem 0.5rem;
}
.section-desc {
    color: #6B7280 !important;
    font-size: 0.8rem;
    margin-bottom: 1.1rem;
    line-height: 1.55;
}

.info-banner {
    background: #F0F9FF;
    border-left: 3px solid #0EA5E9;
    border-radius: 0 6px 6px 0;
    padding: 0.85rem 1.05rem;
    font-size: 0.8rem;
    color: #0C4A6E !important;
    line-height: 1.65;
    margin-bottom: 1.1rem;
}
.info-banner ol {
    margin: 0.35rem 0 0 1.15rem;
    padding: 0;
}

[data-testid="stDownloadButton"] button {
    background-color: #1D4ED8 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 6px !important;
    padding: 0.45rem 1rem !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    transition: background 0.15s;
}
[data-testid="stDownloadButton"] button:hover {
    background-color: #1E40AF !important;
}

[data-testid="stExpander"] {
    background-color: #FFFFFF !important;
    border: 1px solid #E5E7EB !important;
    border-radius: 8px !important;
}
[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary span,
[data-testid="stExpander"] summary svg {
    color: #374151 !important;
    fill: #374151 !important;
    font-size: 0.85rem !important;
}

[data-testid="stImage"],
[data-testid="stPyplot"] {
    background: #FFFFFF !important;
    padding: 0 !important;
    border-radius: 0 !important;
    box-shadow: none !important;
}

hr { border-color: #E5E7EB; margin: 0.5rem 0; }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    file_path = "dataset/stok_mobil.xlsx"
    try:
        df = pd.read_excel(file_path)
    except FileNotFoundError:
        st.error(f"File tidak ditemukan: `{file_path}`")
        st.stop()
    except Exception as e:
        st.error(f"Gagal membaca file Excel: {e}")
        st.stop()

    if df.empty:
        st.warning("Dataset kosong. Pastikan file memiliki data.")
        st.stop()

    rename_cols = {
        "Material":              "Kode Material",
        "Material Description":  "Deskripsi Material",
        "SAP Color Description": "Warna",
        "Construction Year":     "Tahun Pembuatan",
        "RRN Number":            "Nomor RRN",
        "Serial Number":         "Nomor Seri",
        "No. Mesin":             "Nomor Mesin",
        "Plnt":                  "Pabrik (Plant)",
        "Functional Location":   "Lokasi Fungsional",
        "FunctLocDescrip.":      "Deskripsi Lokasi",
        "Parking lot":           "Area Parkir",
        "Billing No":            "Nomor Tagihan",
        "Name 1":                "Nama Pelanggan",
        "Sales Order":           "Nomor Pesanan (SO)",
        "Allocat.SO":            "Alokasi SO",
        "Oprt Num":              "Nomor Operasi",
        "Age":                   "Umur Stok (Hari)",
        "Free Quantity":         "Stok Bebas",
        "Billing Date":          "Tanggal Tagihan",
        "Allocated Qnty":        "Stok Teralokasi",
        "Unrestricted":          "Stok Bebas Blokir",
        "Blocked":               "Stok Diblokir",
        "Status Unit":           "_status_raw",
        "Series":                "Seri Produk",
        "CBG":                   "Cabang",
    }
    df.columns = [str(c).strip() for c in df.columns]
    df.rename(columns=rename_cols, inplace=True)

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].apply(lambda x: str(x).strip() if pd.notna(x) else np.nan)

    num_flags = ["Umur Stok (Hari)", "Stok Bebas", "Stok Teralokasi", "Stok Bebas Blokir", "Stok Diblokir"]
    for col in num_flags:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).astype(int)
        else:
            df[col] = 0

    # Konversi nomor dokumen SAP agar tidak terbaca float (.0) dan tidak masuk statistik numerik
    id_cols = ["Nomor Tagihan", "Nomor Pesanan (SO)", "Alokasi SO", "Nomor Operasi"]
    for col in id_cols:
        if col in df.columns:
            df[col] = (
                pd.to_numeric(df[col], errors="coerce")
                .astype("Int64")
                .astype(str)
                .replace("<NA>", np.nan)
            )

    def derive_status(row):
        no_tagihan = row.get("Nomor Tagihan")
        ada_tagihan = pd.notna(no_tagihan) and str(no_tagihan).strip() != ""
        if row["Stok Diblokir"] == 1:
            return "Diblokir"
        if row["Stok Teralokasi"] == 1:
            return "Teralokasi (SO)"
        if ada_tagihan and row["Stok Bebas"] == 0:
            return "Terbilling / Transit"
        if row["Stok Bebas"] == 1:
            return "Tersedia Bebas"
        return "Perlu Verifikasi"

    df["Status Unit"] = df.apply(derive_status, axis=1)
    df.drop(columns=["_status_raw"], errors="ignore", inplace=True)

    if "Area Parkir" in df.columns:
        df["Area Parkir"] = df["Area Parkir"].fillna("Tidak Tercatat")
        df.loc[df["Area Parkir"].isin(["", "nan", "None"]), "Area Parkir"] = "Tidak Tercatat"

    if "Tahun Pembuatan" in df.columns:
        tahun_num = pd.to_numeric(df["Tahun Pembuatan"], errors="coerce")
        df["Tahun Pembuatan"] = tahun_num.apply(
            lambda x: str(int(x)) if pd.notna(x) else "Tidak Diketahui"
        )
    else:
        df["Tahun Pembuatan"] = "Tidak Diketahui"

    for col_cat in ["Cabang", "Seri Produk"]:
        if col_cat in df.columns:
            df[col_cat] = df[col_cat].fillna("Tidak Diketahui")
            df.loc[df[col_cat].isin(["", "nan", "None"]), col_cat] = "Tidak Diketahui"
        else:
            df[col_cat] = "Tidak Diketahui"

    def aging_label(hari):
        if hari <= 30:
            return "Segar (≤30 hr)"
        if hari <= 90:
            return "Normal (31–90 hr)"
        if hari <= 180:
            return "Waspada (91–180 hr)"
        return "Kritis (>180 hr)"

    df["Kategori Umur"] = df["Umur Stok (Hari)"].apply(aging_label)
    return df


df = load_data()

C_BLUE   = "#2563EB"
C_LBLUE  = "#93C5FD"
C_GREY   = "#9CA3AF"
C_ORANGE = "#F59E0B"
C_GREEN  = "#10B981"
C_RED    = "#EF4444"
BG       = "#FFFFFF"

AGING_ORDER = [
    "Segar (≤30 hr)",
    "Normal (31–90 hr)",
    "Waspada (91–180 hr)",
    "Kritis (>180 hr)"
]
AGING_PALETTE = {
    "Segar (≤30 hr)":      C_GREEN,
    "Normal (31–90 hr)":   C_BLUE,
    "Waspada (91–180 hr)": C_ORANGE,
    "Kritis (>180 hr)":    C_RED,
}
STATUS_PALETTE = {
    "Tersedia Bebas":       C_GREEN,
    "Teralokasi (SO)":      C_BLUE,
    "Terbilling / Transit": C_GREY,
    "Diblokir":             C_ORANGE,
    "Perlu Verifikasi":     C_RED,
}


def chart_header(title: str, question: str):
    st.markdown(
        f"""
        <div class="chart-header">
            <div class="chart-title">{title}</div>
            <div class="chart-question">{question}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def style_ax(ax, xlabel="", ylabel="", title=""):
    ax.set_facecolor(BG)
    ax.figure.set_facecolor(BG)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#E5E7EB")
    ax.spines["bottom"].set_color("#E5E7EB")
    ax.tick_params(colors="#6B7280", labelsize=8)
    ax.xaxis.label.set(color="#6B7280", size=8)
    ax.yaxis.label.set(color="#6B7280", size=8)
    ax.yaxis.grid(True, color="#F9FAFB", linewidth=0.9)
    ax.set_axisbelow(True)
    if title:
        ax.set_title(title, fontsize=9.5, fontweight="bold", color="#111827", pad=12, loc="center")
    if xlabel:
        ax.set_xlabel(xlabel)
    if ylabel:
        ax.set_ylabel(ylabel)


def style_legend(ax, handles=None, y_offset=-0.20, ncol=2):
    kwargs = dict(
        loc="upper center",
        bbox_to_anchor=(0.5, y_offset),
        ncol=ncol,
        fontsize=7.3,
        frameon=True,
        facecolor="#FFFFFF",
        edgecolor="#E5E7EB",
        framealpha=1.0,
        borderpad=0.5,
        labelspacing=0.4,
        handlelength=1.4,
        handletextpad=0.5,
        columnspacing=1.1,
    )
    leg = ax.legend(handles=handles, **kwargs) if handles is not None else ax.legend(**kwargs)
    leg.get_frame().set_linewidth(0.8)
    return leg


def add_bar_labels(ax, bars, fmt="{:,.0f}", total=None, offset_pct=0.015):
    max_val = max((b.get_width() for b in bars), default=0)
    if max_val > 0:
        margin_mult = 1.32 if total else 1.16
        ax.set_xlim(0, max_val * margin_mult)
    for bar in bars:
        val = bar.get_width()
        if val > 0:
            label_text = (
                f"{fmt.format(val)} ({val / total * 100:.1f}%)"
                if total and total > 0
                else fmt.format(val)
            )
            ax.text(
                val + max_val * offset_pct,
                bar.get_y() + bar.get_height() / 2,
                label_text,
                va="center", ha="left",
                fontsize=7.5, color="#374151"
            )


with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <p class="brand-title">INVENTORI KENDARAAN</p>
        <p class="brand-sub">Dashboard Analisis Stok & Aging</p>
    </div>
    <p class="filter-label">Filter Data</p>
    """, unsafe_allow_html=True)

    cabang_list = sorted(df["Cabang"].unique().tolist())
    sel_cabang = st.multiselect("Cabang", cabang_list, default=cabang_list)

    seri_list = sorted(df["Seri Produk"].unique().tolist())
    sel_seri = st.multiselect("Seri Produk", seri_list, default=seri_list)

    status_list = sorted(df["Status Unit"].unique().tolist())
    sel_status = st.multiselect("Status Unit", status_list, default=status_list)

    min_age = int(df["Umur Stok (Hari)"].min())
    max_age = int(df["Umur Stok (Hari)"].max())
    if min_age < max_age:
        sel_age = st.slider("Rentang Umur Stok (Hari)", min_age, max_age, (min_age, max_age))
    else:
        st.info(f"Umur stok tunggal: {min_age} hari")
        sel_age = (min_age, max_age)

    st.markdown("""
    <div class="sidebar-footer">
        Gunakan filter untuk mempersempit<br>
        analisis ke cabang atau seri tertentu.
    </div>
    """, unsafe_allow_html=True)

mask = (
    df["Cabang"].isin(sel_cabang) &
    df["Seri Produk"].isin(sel_seri) &
    df["Status Unit"].isin(sel_status) &
    df["Umur Stok (Hari)"].between(sel_age[0], sel_age[1])
)
df_f = df[mask].copy()

st.markdown("""
<div class="page-header">
    <span class="page-header-title">Manajemen Inventori Kendaraan</span>
    <span class="page-header-sub">Eksplorasi data untuk mengidentifikasi pola, aging stok, dan peluang optimalisasi inventori.</span>
</div>
""", unsafe_allow_html=True)

if df_f.empty:
    st.warning("Tidak ada data yang sesuai dengan kombinasi filter saat ini.")
    st.stop()

total_unit    = len(df_f)
rata_umur     = df_f["Umur Stok (Hari)"].mean()
stok_bebas    = int((df_f["Status Unit"] == "Tersedia Bebas").sum())
stok_diblokir = int((df_f["Status Unit"] == "Diblokir").sum())
stok_kritis   = int(((df_f["Umur Stok (Hari)"] > 180) & (df_f["Status Unit"] != "Terbilling / Transit")).sum())

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Unit",       f"{total_unit:,}")
c2.metric("Rata-rata Umur",   f"{rata_umur:.0f} hr")
c3.metric("Tersedia Bebas",   f"{stok_bebas:,}")
c4.metric("Stok Diblokir",    f"{stok_diblokir:,}")
c5.metric("Kritis (>180 hr)", f"{stok_kritis:,}", delta="Perlu tindakan", delta_color="inverse")

st.markdown("<br>", unsafe_allow_html=True)

tab1, tab2, tab3, tab4 = st.tabs([
    "Distribusi & Komposisi",
    "Perbandingan Cabang",
    "Korelasi & Pola",
    "Data & Preprocessing"
])

with tab1:
    st.markdown("""
    <div class="section-header">
        <h4>Distribusi & Komposisi Inventori</h4>
        <span class="section-tag">Univariat</span>
    </div>
    <p class="section-desc">
        Sebaran setiap variabel secara independen — mulai dari umur stok hingga komposisi status dan seri produk.
    </p>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        with st.container(border=True):
            chart_header(
                "Sebaran Umur Simpan Stok Kendaraan",
                "Pada rentang hari ke berapa unit kendaraan paling banyak menumpuk di gudang?"
            )
            fig, ax = plt.subplots(figsize=(6, 4.0))
            use_kde = df_f["Umur Stok (Hari)"].nunique() > 1
            sns.histplot(
                df_f, x="Umur Stok (Hari)", bins=30, kde=use_kde,
                kde_kws={"cut": 0} if use_kde else {},
                color=C_BLUE, edgecolor="white", linewidth=0.3, alpha=0.85, ax=ax
            )
            ax.axvline(90,  color=C_ORANGE, linestyle="--", lw=1.3)
            ax.axvline(180, color=C_RED,    linestyle="--", lw=1.3)
            ax.set_xlim(left=0)
            style_ax(
                ax,
                xlabel="Umur Stok (Hari)",
                ylabel="Jumlah Unit",
                title="Sebaran Umur Simpan Stok Kendaraan"
            )
            handles = [
                plt.Rectangle((0, 0), 1, 1, facecolor=C_BLUE, alpha=0.85, label="Distribusi Unit"),
                plt.Line2D([0], [0], color=C_ORANGE, linestyle="--", lw=1.3, label="Waspada (90 hr)"),
                plt.Line2D([0], [0], color=C_RED,    linestyle="--", lw=1.3, label="Kritis (180 hr)"),
            ]
            style_legend(ax, handles=handles, y_offset=-0.20, ncol=3)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    with c2:
        with st.container(border=True):
            chart_header(
                "Komposisi Unit per Kategori Aging",
                "Berapa banyak unit yang masih segar dibanding yang sudah masuk zona waspada dan kritis?"
            )
            kat_count = df_f["Kategori Umur"].value_counts().reindex(AGING_ORDER, fill_value=0)
            fig, ax = plt.subplots(figsize=(6, 4.0))
            bars = ax.barh(
                kat_count.index, kat_count.values,
                color=[AGING_PALETTE[k] for k in kat_count.index],
                edgecolor="white", height=0.55
            )
            add_bar_labels(ax, bars, total=total_unit)
            style_ax(
                ax,
                xlabel="Jumlah Unit",
                ylabel="",
                title="Komposisi Unit per Kategori Aging"
            )
            ax.tick_params(axis="y", labelsize=8.5)
            ax.invert_yaxis()
            handles = [
                plt.Rectangle((0, 0), 1, 1, facecolor=AGING_PALETTE[k], label=k)
                for k in AGING_ORDER
            ]
            style_legend(ax, handles=handles, y_offset=-0.20, ncol=2)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    c3, c4 = st.columns(2)

    with c3:
        with st.container(border=True):
            chart_header(
                "Distribusi Unit per Status Operasional",
                "Seberapa besar porsi stok siap jual dibanding unit yang tertahan atau diblokir?"
            )
            status_count = df_f["Status Unit"].value_counts()
            fig, ax = plt.subplots(figsize=(6, 4.0))
            bars = ax.barh(
                status_count.index, status_count.values,
                color=[STATUS_PALETTE.get(s, C_GREY) for s in status_count.index],
                edgecolor="white", height=0.55
            )
            add_bar_labels(ax, bars, total=total_unit)
            style_ax(
                ax,
                xlabel="Jumlah Unit",
                ylabel="Status Unit",
                title="Distribusi Unit per Status Operasional"
            )
            ax.invert_yaxis()
            handles = [
                plt.Rectangle((0, 0), 1, 1, facecolor=STATUS_PALETTE.get(s, C_GREY), label=s)
                for s in status_count.index
            ]
            style_legend(ax, handles=handles, y_offset=-0.20, ncol=2)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    with c4:
        with st.container(border=True):
            chart_header(
                "Distribusi Stok per Seri Produk",
                "Model kendaraan apa saja yang paling mendominasi kapasitas inventori saat ini?"
            )
            top_seri = df_f["Seri Produk"].value_counts().head(10)
            fig, ax = plt.subplots(figsize=(6, 4.0))
            bars = ax.barh(
                top_seri.index[::-1], top_seri.values[::-1],
                color=C_BLUE, edgecolor="white", height=0.55, label="Jumlah Unit Stok"
            )
            add_bar_labels(ax, bars, total=total_unit)
            style_ax(
                ax,
                xlabel="Jumlah Unit",
                ylabel="Seri Produk",
                title="Distribusi Stok per Seri Produk"
            )
            style_legend(ax, y_offset=-0.20, ncol=1)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

with tab2:
    st.markdown("""
    <div class="section-header">
        <h4>Perbandingan Performa Antar Cabang</h4>
        <span class="section-tag">Bivariat</span>
    </div>
    <p class="section-desc">
        Membandingkan metrik kunci di setiap cabang untuk mendeteksi ketimpangan distribusi stok dan kecepatan rotasi.
    </p>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        with st.container(border=True):
            chart_header(
                "Sebaran & Median Umur Stok per Cabang",
                "Cabang mana yang memiliki perputaran stok paling lambat dan penumpukan unit berumur tua?"
            )
            order_cbg = (
                df_f.groupby("Cabang")["Umur Stok (Hari)"]
                .median().sort_values(ascending=False).index
            )
            fig, ax = plt.subplots(figsize=(6, 4.2))
            sns.boxplot(
                data=df_f, x="Cabang", y="Umur Stok (Hari)", order=order_cbg,
                color=C_LBLUE, linecolor=C_BLUE, linewidth=0.9, fliersize=2.5,
                flierprops=dict(marker="o", markerfacecolor=C_ORANGE, markeredgecolor=C_ORANGE, alpha=0.5),
                ax=ax
            )
            ax.axhline(90,  color=C_ORANGE, linestyle="--", lw=1.1, alpha=0.8)
            ax.axhline(180, color=C_RED,    linestyle="--", lw=1.1, alpha=0.8)
            style_ax(
                ax,
                xlabel="Cabang",
                ylabel="Umur Stok (Hari)",
                title="Sebaran & Median Umur Stok per Cabang"
            )
            plt.xticks(rotation=30, ha="right")
            handles = [
                plt.Rectangle((0, 0), 1, 1, facecolor=C_LBLUE, edgecolor=C_BLUE, label="Sebaran Umur (IQR)"),
                plt.Line2D([0], [0], color=C_ORANGE, linestyle="--", lw=1.1, label="Waspada (90 hr)"),
                plt.Line2D([0], [0], color=C_RED,    linestyle="--", lw=1.1, label="Kritis (180 hr)"),
            ]
            style_legend(ax, handles=handles, y_offset=-0.30, ncol=3)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    with c2:
        with st.container(border=True):
            chart_header(
                "Proporsi Status Unit di Setiap Cabang (%)",
                "Bagaimana perbandingan proporsi unit siap jual dan stok tertahan di masing-masing cabang?"
            )
            active_statuses = [s for s in STATUS_PALETTE if s in df_f["Status Unit"].unique()]
            pivot = (
                df_f.groupby(["Cabang", "Status Unit"])
                .size().unstack(fill_value=0)
                .reindex(columns=active_statuses, fill_value=0)
            )
            totals_cbg = pivot.sum(axis=1).sort_values(ascending=False)
            pivot_sorted = pivot.loc[totals_cbg.index]
            pivot_pct_cbg = pivot_sorted.div(totals_cbg, axis=0) * 100

            fig, ax = plt.subplots(figsize=(6, 4.2))
            bottom = np.zeros(len(pivot_pct_cbg))
            for col in pivot_pct_cbg.columns:
                vals = pivot_pct_cbg[col].values
                ax.bar(
                    range(len(pivot_pct_cbg)), vals, bottom=bottom,
                    label=col, color=STATUS_PALETTE.get(col, C_GREY),
                    edgecolor="white", width=0.58
                )
                bottom += vals
            ax.set_ylim(0, 105)
            ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter())
            ax.set_xticks(range(len(pivot_pct_cbg)))
            ax.set_xticklabels(
                [f"{cbg} ({totals_cbg[cbg]})" for cbg in pivot_pct_cbg.index],
                rotation=35, ha="right", fontsize=7.5
            )
            style_ax(
                ax,
                xlabel="Cabang (Total Unit)",
                ylabel="Proporsi (%)",
                title="Proporsi Status Unit di Setiap Cabang (%)"
            )
            style_legend(ax, y_offset=-0.34, ncol=2)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    c3, c4 = st.columns(2)

    with c3:
        with st.container(border=True):
            chart_header(
                "Median Umur Stok per Seri Produk",
                "Seri kendaraan mana yang median waktu simpannya sudah melewati batas waspada 90 hari?"
            )
            med_seri = (
                df_f.groupby("Seri Produk")["Umur Stok (Hari)"]
                .median().sort_values(ascending=False).reset_index()
            )
            fig, ax = plt.subplots(figsize=(6, 4.2))
            colors_seri = [C_ORANGE if v > 90 else C_BLUE for v in med_seri["Umur Stok (Hari)"]]
            bars = ax.barh(
                med_seri["Seri Produk"][::-1], med_seri["Umur Stok (Hari)"][::-1],
                color=colors_seri[::-1], edgecolor="white", height=0.55
            )
            add_bar_labels(ax, bars, fmt="{:,.1f}")
            ax.axvline(90, color=C_ORANGE, linestyle="--", lw=1.1)
            style_ax(
                ax,
                xlabel="Median Umur (Hari)",
                ylabel="Seri Produk",
                title="Median Umur Stok per Seri Produk"
            )
            handles = [
                plt.Rectangle((0, 0), 1, 1, facecolor=C_BLUE,   label="Normal (≤90 hr)"),
                plt.Rectangle((0, 0), 1, 1, facecolor=C_ORANGE, label="Melewati Waspada (>90 hr)"),
                plt.Line2D([0], [0], color=C_ORANGE, linestyle="--", lw=1.1, label="Batas Waspada (90 hr)"),
            ]
            style_legend(ax, handles=handles, y_offset=-0.20, ncol=2)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    with c4:
        with st.container(border=True):
            chart_header(
                "Matriks Unit per Cabang & Kategori Aging",
                "Di cabang mana konsentrasi unit waspada dan kritis paling tinggi untuk diprioritaskan?"
            )
            pivot_aging = (
                df_f.groupby(["Cabang", "Kategori Umur"])
                .size().unstack(fill_value=0)
                .reindex(columns=AGING_ORDER, fill_value=0)
            )
            pivot_aging_sorted = pivot_aging.loc[pivot_aging.sum(axis=1).sort_values(ascending=False).index]

            fig, ax = plt.subplots(figsize=(6, 4.2))
            sns.heatmap(
                pivot_aging_sorted, annot=True, fmt="d", cmap="Blues",
                linewidths=0.6, linecolor="#E5E7EB",
                annot_kws={"size": 8}, ax=ax,
                cbar_kws={"orientation": "horizontal", "shrink": 0.75, "aspect": 28, "pad": 0.24}
            )
            cbar = ax.collections[0].colorbar
            cbar.ax.tick_params(labelsize=7.5, colors="#6B7280")
            cbar.set_label("Jumlah Unit", fontsize=7.5, color="#6B7280", labelpad=4)
            ax.set_facecolor(BG)
            ax.figure.set_facecolor(BG)
            ax.set_title(
                "Matriks Unit per Cabang & Kategori Aging",
                fontsize=9.5, fontweight="bold", color="#111827", pad=12, loc="center"
            )
            ax.set_xlabel("Kategori Umur", color="#6B7280", size=8, labelpad=6)
            ax.set_ylabel("Cabang", color="#6B7280", size=8, labelpad=6)
            ax.tick_params(colors="#6B7280", labelsize=8)
            plt.xticks(rotation=20, ha="right")
            plt.yticks(rotation=0)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

with tab3:
    st.markdown("""
    <div class="section-header">
        <h4>Korelasi & Pola Antar Variabel</h4>
        <span class="section-tag">Multivariat</span>
    </div>
    <p class="section-desc">
        Memahami hubungan simultan antara tiga variabel atau lebih untuk menggali akar penyebab penumpukan stok.
    </p>
    """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)

    with c1:
        with st.container(border=True):
            chart_header(
                "Sebaran Umur Stok per Seri Produk & Status",
                "Apakah model kendaraan tertentu menumpuk pada status operasional tertentu?"
            )
            seri_order = (
                df_f.groupby("Seri Produk")["Umur Stok (Hari)"]
                .median().sort_values(ascending=False).index.tolist()
            )
            status_present = [
                s for s in STATUS_PALETTE
                if s in df_f["Status Unit"].unique()
            ]

            fig, ax = plt.subplots(figsize=(6, 4.4))
            sns.boxplot(
                data=df_f, x="Seri Produk", y="Umur Stok (Hari)",
                hue="Status Unit", order=seri_order, hue_order=status_present,
                palette=STATUS_PALETTE,
                linewidth=0.85, fliersize=2.5,
                flierprops=dict(marker="o", alpha=0.4), ax=ax
            )
            if ax.get_legend() is not None:
                ax.get_legend().remove()
            ax.axhline(90,  color=C_ORANGE, linestyle="--", lw=1.1, alpha=0.8)
            ax.axhline(180, color=C_RED,    linestyle="--", lw=1.1, alpha=0.8)
            style_ax(
                ax,
                xlabel="Seri Produk",
                ylabel="Umur Stok (Hari)",
                title="Sebaran Umur Stok per Seri Produk & Status"
            )
            plt.xticks(rotation=25, ha="right")
            handles = [
                plt.Rectangle((0, 0), 1, 1, facecolor=STATUS_PALETTE[s], label=s)
                for s in status_present
            ] + [
                plt.Line2D([0], [0], color=C_ORANGE, linestyle="--", lw=1.1, label="Waspada (90 hr)"),
                plt.Line2D([0], [0], color=C_RED,    linestyle="--", lw=1.1, label="Kritis (180 hr)"),
            ]
            style_legend(ax, handles=handles, y_offset=-0.28, ncol=3)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    with c2:
        with st.container(border=True):
            chart_header(
                "Proporsi Kategori Aging di Tiap Status Unit (%)",
                "Status operasional mana yang memiliki persentase risiko aging paling dominan?"
            )
            pivot = (
                df_f.groupby(["Status Unit", "Kategori Umur"])
                .size().unstack(fill_value=0)
                .reindex(columns=AGING_ORDER, fill_value=0)
            )
            status_totals = pivot.sum(axis=1)
            pivot_pct = pivot.div(status_totals, axis=0) * 100

            x = np.arange(len(pivot_pct))
            width = 0.2
            aging_colors = [AGING_PALETTE[k] for k in AGING_ORDER]

            fig, ax = plt.subplots(figsize=(6, 4.4))
            for i, (col, color) in enumerate(zip(AGING_ORDER, aging_colors)):
                offset = (i - 1.5) * width
                ax.bar(
                    x + offset, pivot_pct[col], width,
                    label=col, color=color, edgecolor="white", linewidth=0.5
                )
            ax.set_xticks(x)
            ax.set_xticklabels(
                [f"{st_name}\n(n={status_totals[st_name]:,})" for st_name in pivot_pct.index],
                rotation=15, ha="right", fontsize=7.8
            )
            ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter())
            style_ax(
                ax,
                xlabel="Status Unit",
                ylabel="Proporsi (%)",
                title="Proporsi Kategori Aging di Tiap Status Unit (%)"
            )
            style_legend(ax, y_offset=-0.28, ncol=2)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    c3, c4 = st.columns(2)

    with c3:
        with st.container(border=True):
            chart_header(
                "Proporsi Risiko Aging per Seri Produk (%)",
                "Seri produk mana yang memiliki persentase stok mengendap tertinggi?"
            )
            pivot_seri = (
                df_f.groupby(["Seri Produk", "Kategori Umur"])
                .size().unstack(fill_value=0)
                .reindex(columns=AGING_ORDER, fill_value=0)
            )
            pivot_seri_pct = pivot_seri.div(pivot_seri.sum(axis=1), axis=0) * 100
            pivot_seri_pct = pivot_seri_pct.loc[
                pivot_seri_pct[["Waspada (91–180 hr)", "Kritis (>180 hr)"]].sum(axis=1)
                .sort_values(ascending=True).index
            ]

            fig, ax = plt.subplots(figsize=(6, 4.4))
            bottom = np.zeros(len(pivot_seri_pct))
            for col, color in zip(AGING_ORDER, [AGING_PALETTE[k] for k in AGING_ORDER]):
                vals = pivot_seri_pct[col].values
                ax.barh(
                    range(len(pivot_seri_pct)), vals, left=bottom,
                    label=col, color=color, edgecolor="white", height=0.58
                )
                bottom += vals
            ax.set_xlim(0, 100)
            ax.set_yticks(range(len(pivot_seri_pct)))
            ax.set_yticklabels(pivot_seri_pct.index, fontsize=8.5)
            ax.xaxis.set_major_formatter(matplotlib.ticker.PercentFormatter())
            ax.axvline(50, color=C_GREY, linestyle="--", lw=0.8, alpha=0.5)
            style_ax(
                ax,
                xlabel="Proporsi (%)",
                ylabel="",
                title="Proporsi Risiko Aging per Seri Produk (%)"
            )
            style_legend(ax, y_offset=-0.20, ncol=2)
            plt.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

    with c4:
        with st.container(border=True):
            chart_header(
                "Median Umur & Volume Unit per Seri dan Status",
                "Kombinasi seri produk dan status mana yang menyimpan unit paling banyak dengan umur simpan tinggi?"
            )
            summary = (
                df_f.groupby(["Seri Produk", "Status Unit"])["Umur Stok (Hari)"]
                .agg(["mean", "median", "count"])
                .reset_index()
            )
            summary = summary[summary["count"] >= 3]

            if summary.empty:
                st.info("Data tidak mencukupi (minimal 3 unit per kombinasi Seri × Status) untuk filter saat ini.")
            else:
                fig, ax = plt.subplots(figsize=(6, 4.4))
                for status in summary["Status Unit"].unique():
                    sub = summary[summary["Status Unit"] == status]
                    ax.scatter(
                        sub["median"], sub["Seri Produk"],
                        color=STATUS_PALETTE.get(status, C_GREY),
                        s=sub["count"] * 1.2 + 20,
                        alpha=0.75, label=status, edgecolors="white", linewidth=0.5, zorder=3
                    )
                ax.axvline(90,  color=C_ORANGE, linestyle="--", lw=1, alpha=0.7, label="Waspada (90 hr)")
                ax.axvline(180, color=C_RED,    linestyle="--", lw=1, alpha=0.7, label="Kritis (180 hr)")
                style_ax(
                    ax,
                    xlabel="Median Umur Stok (Hari) | Ukuran Titik = Volume Unit",
                    ylabel="Seri Produk",
                    title="Median Umur & Volume Unit per Seri dan Status"
                )
                ax.xaxis.grid(True, color="#F9FAFB", linewidth=0.8)
                ax.yaxis.grid(False)
                style_legend(ax, y_offset=-0.20, ncol=3)
                plt.tight_layout()
                st.pyplot(fig)
                plt.close(fig)

with tab4:
    st.markdown("""
    <div class="section-header">
        <h4>Laporan Preprocessing & Data Lengkap</h4>
        <span class="section-tag">Data Quality</span>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='info-banner'>
        <b>Ringkasan Preprocessing yang Diterapkan:</b>
        <ol>
            <li><b>Status Unit</b> — direkonstruksi dari kombinasi Stok Diblokir, Stok Teralokasi, Nomor Tagihan, dan Stok Bebas karena kolom sumber kosong.</li>
            <li><b>Nomor Dokumen SAP</b> — Nomor Tagihan, Nomor Pesanan (SO), Alokasi SO, dan Nomor Operasi dikonversi dari float ke string integer bersih tanpa akhiran <code>.0</code>.</li>
            <li><b>Area Parkir & Kolom Konstan</b> — nilai kosong pada Area Parkir dilabeli <i>Tidak Tercatat</i>, sedangkan Tahun Pembuatan terdeteksi bernilai tunggal sehingga tidak dijadikan sumbu pembanding.</li>
            <li><b>Kolom Transaksi</b> — null pada Nomor Tagihan dan Nama Pelanggan dipertahankan sebagai indikator semantik unit belum terjual.</li>
            <li><b>Kategori Umur</b> — diskritisasi variabel kontinu menjadi 4 kelas risiko: Segar, Normal, Waspada, dan Kritis.</li>
        </ol>
    </div>
    """, unsafe_allow_html=True)

    dup_rows = int(df_f.duplicated().sum())
    dup_pk   = int(df_f["Nomor Seri"].duplicated().sum()) if "Nomor Seri" in df_f.columns else dup_rows

    col_a, col_b, col_c, col_d = st.columns(4)
    col_a.metric("Baris Ditampilkan", f"{len(df_f):,}")
    col_b.metric("Total Kolom",       f"{len(df_f.columns):,}")
    col_c.metric("Missing (aktif)",   f"{df_f.isnull().sum().sum():,}")
    col_d.metric("Duplikat (Baris / Seri)", f"{dup_rows:,} / {dup_pk:,}")

    st.markdown("<br>", unsafe_allow_html=True)

    @st.cache_data
    def to_csv(data):
        return data.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Unduh Data Terfilter (.csv)",
        data=to_csv(df_f),
        file_name="inventori_bersih.csv",
        mime="text/csv"
    )

    st.markdown("<br>", unsafe_allow_html=True)
    with st.expander("Statistik Deskriptif", expanded=False):
        desc_df = df_f.describe(include="all").T
        num_cols = df_f.select_dtypes(include=[np.number]).columns
        desc_df["median"] = np.nan
        desc_df["IQR"] = np.nan
        desc_df["skewness"] = np.nan
        for col in num_cols:
            s = df_f[col].dropna()
            if not s.empty:
                desc_df.loc[col, "median"] = s.median()
                desc_df.loc[col, "IQR"] = s.quantile(0.75) - s.quantile(0.25)
                desc_df.loc[col, "skewness"] = s.skew() if len(s) > 2 else 0.0

        desc_df = desc_df.apply(
            lambda col: col.map(
                lambda x: f"{x:,.2f}"
                if isinstance(x, (int, float, np.number)) and pd.notna(x)
                else ("-" if pd.isna(x) else str(x))
            )
        )
        st.dataframe(desc_df, use_container_width=True)

    st.markdown("**Tabel Data Inventori**")
    st.dataframe(df_f, use_container_width=True, height=440)