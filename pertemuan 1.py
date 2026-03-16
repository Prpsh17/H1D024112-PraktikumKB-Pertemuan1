import random   
import time     

bank_soal = [
    {
        "pertanyaan": "Apa ibu kota negara Indonesia?",
        "pilihan"   : ["A. Surabaya", "B. Bandung", "C. Jakarta", "D. Medan"],
        "jawaban"   : "C"
    },
    {
        "pertanyaan": "Berapa hasil dari 8 x 7?",
        "pilihan"   : ["A. 54", "B. 56", "C. 58", "D. 60"],
        "jawaban"   : "B"
    },
    {
        "pertanyaan": "Siapakah Presiden pertama Indonesia?",
        "pilihan"   : ["A. Soeharto", "B. Habibie", "C. Soekarno", "D. Megawati"],
        "jawaban"   : "C"
    },
    {
        "pertanyaan": "Siapa orang paling ganteng di dunia?",
        "pilihan"   : ["A. Justin Bieber", "B. P Diddy", "C. Bruno Mars", "D. Soeharto"],
        "jawaban"   : "D"
    },
    {
        "pertanyaan": "Apa nama bahasa pemrograman yang kita pakai sekarang?",
        "pilihan"   : ["A. Java", "B. Python", "C. C++", "D. PHP"],
        "jawaban"   : "B"
    },
]

HURUF_VALID = ("A", "B", "C", "D")
print("=" * 45)
print("       SELAMAT DATANG DI KUIS!")
print("=" * 45)
time.sleep(1)   

nama = input("\nMasukkan nama kamu: ")


if nama == "":
    nama = "Peserta"

print(f"\nHalo, {nama}! Kuis akan segera dimulai...")
time.sleep(1)
random.shuffle(bank_soal)
skor = 0
nomor = 1

for soal in bank_soal:

    print("\n" + "-" * 45)
    print(f"Soal {nomor}: {soal['pertanyaan']}")
    print()

    for pilihan in soal["pilihan"]:
        print(f"   {pilihan}")

    print()

    while True:
        jawaban_user = input("Jawaban kamu (A/B/C/D): ").upper()

        if jawaban_user in HURUF_VALID:
            break  
        else:
            print("Masukkan hanya huruf A, B, C, atau D!")

    if jawaban_user == soal["jawaban"]:
        print("Benar!")
        skor += 1
    else:
        print(f"! Jawaban yang benar adalah: {soal['jawaban']}")

    time.sleep(1)   
    nomor += 1
for soal in bank_soal:

    print("\n" + "-" * 45)
    print(f"Soal {nomor}: {soal['pertanyaan']}")
    print()

    for pilihan in soal["pilihan"]:
        print(f"   {pilihan}")

    print()

    while True:
        jawaban_user = input("Jawaban kamu (A/B/C/D): ").upper()

        if jawaban_user in HURUF_VALID:
            break
        else:
            print("Masukkan hanya huruf A, B, C, atau D!")

    if jawaban_user == soal["jawaban"]:
        print("Benar!")
        skor += 1
    else:
        print(f"! Jawaban yang benar adalah: {soal['jawaban']}")

    time.sleep(1)
    nomor += 1

total_soal = len(bank_soal)   # len() pada list
nilai      = (skor / total_soal) * 100

print("\n" + "=" * 45)
print("           HASIL KUIS KAMU")
print("=" * 45)
print(f"  Nama         : {nama}")
print(f"  Jawaban Benar: {skor} dari {total_soal} soal")
print(f"  Nilai        : {nilai:.0f}")
print("-" * 45)

if nilai == 100:
    print("  Predikat     : SEMPURNA!")
elif nilai >= 80:
    print("  Predikat     : BAGUS SEKALI!")
elif nilai >= 60:
    print("  Predikat     : CUKUP BAIK")
elif nilai >= 40:
    print("  Predikat     : PERLU BELAJAR LAGI")
else:
    print("  Predikat     : JANGAN MENYERAH!")

print("=" * 45)
print("  Terima kasih sudah mengikuti kuis!")
print("=" * 45)
