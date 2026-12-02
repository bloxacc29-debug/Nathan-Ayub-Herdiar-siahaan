import unicodedata

import streamlit as st


def normalize(text: str) -> str:
    """Samakan huruf dan abaikan spasi, tanda baca, serta aksen."""
    text = unicodedata.normalize("NFKD", text.casefold())
    return "".join(char for char in text if char.isalnum())


st.set_page_config(page_title="Pemeriksa Kata", page_icon="🔤", layout="centered")
st.title("🔤 Pemeriksa Kata")
st.write("Periksa apakah teks merupakan palindrom atau dua teks merupakan anagram.")

with st.container(border=True):
    st.subheader("1. Palindrom")
    st.caption("Kata atau kalimat yang sama saat dibaca dari depan dan belakang.")
    palindrome_text = st.text_input("Masukkan kata atau kalimat", key="palindrome_input", placeholder="Contoh: Kasur ini rusak")
    if st.button("Periksa Palindrom", use_container_width=True):
        value = normalize(palindrome_text)
        if not value:
            st.warning("Masukkan kata atau kalimat terlebih dahulu.")
        elif value == value[::-1]:
            st.success("Ya, ini palindrom! ✓")
        else:
            st.error("Bukan palindrom. ✗")

with st.container(border=True):
    st.subheader("2. Anagram")
    st.caption("Dua kata atau kalimat dengan susunan huruf yang sama.")
    first_text = st.text_input("Teks pertama", key="anagram_first", placeholder="Contoh: listen")
    second_text = st.text_input("Teks kedua", key="anagram_second", placeholder="Contoh: silent")
    if st.button("Periksa Anagram", use_container_width=True):
        first = normalize(first_text)
        second = normalize(second_text)
        if not first or not second:
            st.warning("Isi kedua teks terlebih dahulu.")
        elif sorted(first) == sorted(second):
            st.success("Ya, keduanya anagram! ✓")
        else:
            st.error("Bukan anagram. ✗")

st.caption("Spasi, tanda baca, kapital, dan aksen diabaikan saat pemeriksaan.")
