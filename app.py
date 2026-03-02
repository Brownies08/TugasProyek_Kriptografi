import streamlit as st
import algoritma # Memanggil file algoritma.py buatanmu


# --- TAMPILAN ANTARMUKA WEB ---

st.title("🔐Kalkulator Kriptografi Klasik🔐")
st.write("Tugas Proyek: Implementasi Web Based Sederhana")
st.write("Nama: Anisa Anastasya")
st.write("NIM: 21120123130080")
st.write("Mata Kuliah/Kelas: Kriptografi/A")

# Memilih jenis cipher
cipher_choice = st.selectbox(
    "Pilih Algoritma Cipher:", 
    ["Vigenere Cipher", "Affine Cipher", "Playfair Cipher", "Hill Cipher", "Enigma Cipher"]
)

# Memilih mode enkripsi atau dekripsi
mode = st.radio("Pilih Mode:", ["Encrypt", "Decrypt"], horizontal=True)

# Input teks utama
text_input = st.text_area("Masukkan Teks (Plainteks/Cipherteks):", height=150)

st.markdown("---")
st.subheader("Pengaturan Kunci")

# Logika Tampilan & Pemanggilan Algoritma berdasarkan pilihan
if cipher_choice == "Vigenere Cipher":
    key = st.text_input("Masukkan Kunci (Huruf):", value="KUNCI")
    if st.button("Jalankan Proses"):
        if text_input:
            hasil = algoritma.vigenere_cipher(text_input, key, mode.lower())
            st.success("Hasil:")
            st.code(hasil)
        else:
            st.warning("Teks tidak boleh kosong!")

elif cipher_choice == "Affine Cipher":
    st.info("Rumus Affine Cipher: E(x) = (ax + b) mod 26")
    col1, col2 = st.columns(2)
    a = col1.number_input("Nilai a (Koprima dengan 26, misal: 1, 3, 5, 7, 9, 11...):", min_value=1, value=5, step=2)
    b = col2.number_input("Nilai b (Shift):", min_value=0, value=8)
    if st.button("Jalankan Proses"):
        if text_input:
            hasil = algoritma.affine_cipher(text_input, a, b, mode.lower())
            if "Error" in hasil:
                st.error(hasil)
            else:
                st.success("Hasil:")
                st.code(hasil)
        else:
            st.warning("Teks tidak boleh kosong!")

elif cipher_choice == "Playfair Cipher":
    st.info("Catatan: Huruf 'J' akan digabung dengan 'I', dan teks akan diproses berpasangan (digram).")
    key = st.text_input("Masukkan Kunci Kata (Huruf):", value="TEKNIK")
    if st.button("Jalankan Proses"):
        if text_input:
            hasil = algoritma.playfair_cipher(text_input, key, mode.lower())
            st.success("Hasil:")
            st.code(hasil)
        else:
            st.warning("Teks tidak boleh kosong!")

elif cipher_choice == "Hill Cipher":
    st.write("Format Kunci Matriks 2x2: Masukkan 4 angka dipisahkan koma (contoh: 3,3,2,5)")
    matrix_input = st.text_input("Masukkan Matriks Kunci:", value="3,3,2,5")
    if st.button("Jalankan Proses"):
        if text_input:
            hasil = algoritma.hill_cipher(text_input, matrix_input, mode.lower())
            if "Error" in hasil:
                st.error(hasil)
            else:
                st.success("Hasil:")
                st.code(hasil)
        else:
            st.warning("Teks tidak boleh kosong!")

elif cipher_choice == "Enigma Cipher":
    st.write("Simulasi 1 Rotor Berputar (Shift bertambah 1 setiap memproses huruf)")
    start_pos = st.number_input("Posisi Awal Rotor (Angka shift awal):", min_value=1, value=1)
    if st.button("Jalankan Proses"):
        if text_input:
            hasil = algoritma.enigma_cipher(text_input, start_pos, mode.lower())
            st.success("Hasil:")
            st.code(hasil)
        else:
            st.warning("Teks tidak boleh kosong!")