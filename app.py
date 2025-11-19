import streamlit as st

def hitung_imt(berat_kg, tinggi_m):
    """Menghitung Indeks Massa Tubuh."""
    # Pastikan tinggi_m tidak nol untuk menghindari error
    if tinggi_m == 0:
        return 0
    imt = berat_kg / (tinggi_m ** 2)
    return imt

def tentukan_kategori(imt):
    """Menentukan kategori berdasarkan nilai IMT."""
    if imt < 18.5:
        return "Kurang berat badan"
    elif 18.5 <= imt < 25.0:
        return "Normal (Berat badan ideal)"
    elif 25.0 <= imt < 30.0:
        return "Kelebihan berat badan"
    else:
        return "Obesitas"

# --- Antarmuka Streamlit ---
st.title("🧮 Kalkulator Indeks Massa Tubuh (IMT)")
st.caption("Aplikasi ini menghitung IMT Anda: $IMT = \frac{Berat\;(kg)}{Tinggi^2\;(m)}$")

# 1. Input menggunakan widget Streamlit
berat = st.number_input(
    "Masukkan berat badan Anda (kg):",
    min_value=1.0,
    max_value=300.0,
    value=60.0,  # Nilai default
    step=0.1
)

tinggi = st.number_input(
    "Masukkan tinggi badan Anda (meter):",
    min_value=0.5,
    max_value=3.0,
    value=1.70, # Nilai default
    step=0.01
)

# 2. Tombol untuk memicu perhitungan
if st.button("Hitung IMT"):
    # Cek input yang valid
    if berat <= 0 or tinggi <= 0:
        st.error("Masukkan nilai berat dan tinggi yang valid (lebih dari nol).")
    else:
        # Panggil fungsi hitung dan kategori
        hasil_imt = hitung_imt(berat, tinggi)
        kategori = tentukan_kategori(hasil_imt)

        # 3. Tampilkan Hasil
        st.subheader("--- Hasil Perhitungan ---")
        
        # Tampilkan IMT dengan 2 angka desimal
        st.metric(label="Nilai IMT Anda", value=f"{hasil_imt:.2f}")

        # Tampilkan Kategori dengan penanda visual
        if kategori == "Normal (Berat badan ideal)":
            st.success(f"Kategori: **{kategori}** 🎉")
        elif kategori in ["Kurang berat badan", "Kelebihan berat badan"]:
            st.warning(f"Kategori: **{kategori}** ⚠️")
        else: # Obesitas
            st.error(f"Kategori: **{kategori}** 🚨")