import tkinter as tk
from tkinter import ttk
import re
import unicodedata


def normalize(text):
    """Samakan huruf dan abaikan spasi, tanda baca, serta aksen."""
    text = unicodedata.normalize("NFKD", text.casefold())
    return "".join(char for char in text if char.isalnum())


def check_palindrome():
    value = normalize(palindrome_entry.get())
    if not value:
        palindrome_result.config(text="Masukkan kata atau kalimat terlebih dahulu.", foreground="#b45309")
        return
    is_palindrome = value == value[::-1]
    palindrome_result.config(
        text=("Ya, ini palindrom. ✓" if is_palindrome else "Bukan palindrom. ✗"),
        foreground=("#15803d" if is_palindrome else "#b91c1c"),
    )


def check_anagram():
    first = normalize(first_entry.get())
    second = normalize(second_entry.get())
    if not first or not second:
        anagram_result.config(text="Isi kedua kata atau kalimat terlebih dahulu.", foreground="#b45309")
        return
    is_anagram = sorted(first) == sorted(second)
    anagram_result.config(
        text=("Ya, keduanya anagram. ✓" if is_anagram else "Bukan anagram. ✗"),
        foreground=("#15803d" if is_anagram else "#b91c1c"),
    )


root = tk.Tk()
root.title("Cek Palindrom & Anagram")
root.geometry("520x470")
root.minsize(440, 420)
root.configure(bg="#f1f5f9")

style = ttk.Style()
style.theme_use("clam")
style.configure("TFrame", background="#f1f5f9")
style.configure("Card.TFrame", background="white")
style.configure("TLabel", background="white", font=("Segoe UI", 10))
style.configure("Title.TLabel", background="#f1f5f9", foreground="#0f172a", font=("Segoe UI", 20, "bold"))
style.configure("Hint.TLabel", background="white", foreground="#64748b", font=("Segoe UI", 9))
style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=(12, 7))
style.configure("TEntry", padding=8, font=("Segoe UI", 11))

main = ttk.Frame(root, padding=24)
main.pack(fill="both", expand=True)
ttk.Label(main, text="Pemeriksa Kata", style="Title.TLabel").pack(anchor="w")
ttk.Label(main, text="Periksa palindrom dan anagram dengan mudah.", background="#f1f5f9", foreground="#475569").pack(anchor="w", pady=(3, 18))

pal_card = ttk.Frame(main, style="Card.TFrame", padding=16)
pal_card.pack(fill="x", pady=(0, 12))
ttk.Label(pal_card, text="1. Palindrom", font=("Segoe UI", 13, "bold")).pack(anchor="w")
ttk.Label(pal_card, text="Kata/kalimat yang sama saat dibaca dari depan dan belakang.", style="Hint.TLabel").pack(anchor="w", pady=(2, 10))
palindrome_entry = ttk.Entry(pal_card)
palindrome_entry.pack(fill="x", pady=(0, 9))
ttk.Button(pal_card, text="Periksa Palindrom", command=check_palindrome).pack(anchor="w")
palindrome_result = tk.Label(pal_card, text="", bg="white", font=("Segoe UI", 10, "bold"))
palindrome_result.pack(anchor="w", pady=(9, 0))

ana_card = ttk.Frame(main, style="Card.TFrame", padding=16)
ana_card.pack(fill="x")
ttk.Label(ana_card, text="2. Anagram", font=("Segoe UI", 13, "bold")).pack(anchor="w")
ttk.Label(ana_card, text="Dua teks dengan susunan huruf yang sama.", style="Hint.TLabel").pack(anchor="w", pady=(2, 10))
first_entry = ttk.Entry(ana_card)
first_entry.pack(fill="x", pady=(0, 7))
first_entry.insert(0, "Kata pertama")
second_entry = ttk.Entry(ana_card)
second_entry.pack(fill="x", pady=(0, 9))
second_entry.insert(0, "Kata kedua")
ttk.Button(ana_card, text="Periksa Anagram", command=check_anagram).pack(anchor="w")
anagram_result = tk.Label(ana_card, text="", bg="white", font=("Segoe UI", 10, "bold"))
anagram_result.pack(anchor="w", pady=(9, 0))

ttk.Label(main, text="Spasi, tanda baca, kapital, dan aksen diabaikan.", background="#f1f5f9", foreground="#64748b", font=("Segoe UI", 9)).pack(anchor="w", pady=(12, 0))

root.bind("<Return>", lambda event: check_palindrome())
root.mainloop()
