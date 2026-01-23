import random
import datetime

LOG_FAYL = "oyun_tarix.txt"

def log_yozish(xabar):
    """O'yin tarixini faylga yozish"""
    with open(LOG_FAYL, "a", encoding="utf-8") as f:
        vaqt = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"[{vaqt}] {xabar}\n")

def rangli_matn(matn, rang):
    """Terminal uchun rangli matn"""
    ranglar = {
        "yashil": "\033[92m",
        "qizil": "\033[91m",
        "sariq": "\033[93m",
        "ko'k": "\033[94m",
        "reset": "\033[0m"
    }
    return f"{ranglar.get(rang, '')}{matn}{ranglar['reset']}"

def salom():
    """O'yin boshlanishi"""
    print("\n" + "=" * 50)
    print(rangli_matn("🎮 SON TOPISH O'YINI 🎮", "ko'k"))
    print("=" * 50)
    print("\n📌 Qoidalar:")
    print("  • Men 1 dan 100 gacha son o'ylayman")
    print("  • Siz topishga harakat qilasiz")
    print("  • Har bir taxminga yordam beraman\n")

def qiyinlik_tanlash():
    """Qiyinlik darajasini tanlash"""
    print(rangli_matn("\n🎯 Qiyinlik darajasini tanlang:", "sariq"))
    print("  1️⃣  Oson (12 ta urinish)")
    print("  2️⃣  O'rta (8 ta urinish)")
    print("  3️⃣  Qiyin (5 ta urinish)")

    while True:
        tanlov = input("\nTanlovingiz (1-3): ").strip()
        if tanlov == "1":
            return 12, "Oson"
        elif tanlov == "2":
            return 8, "O'rta"
        elif tanlov == "3":
            return 5, "Qiyin"
        else:
            print(rangli_matn("❌ Faqat 1, 2 yoki 3 kiriting!", "qizil"))

def statistika_korsatish(taxminlar, son, yutdi):
    """O'yin statistikasi"""
    if not taxminlar:
        return

    print(rangli_matn("\n📊 STATISTIKA:", "ko'k"))
    print(f"  • Jami urinishlar: {len(taxminlar)}")
    print(f"  • Taxminlaringiz: {taxminlar}")

    if not yutdi:
        eng_yaqin = min(taxminlar, key=lambda x: abs(x - son))
        print(f"  • Eng yaqin taxmin: {eng_yaqin} (farq: {abs(eng_yaqin - son)})")

def oyun():
    """Asosiy o'yin"""
    salom()

    urinishlar, daraja = qiyinlik_tanlash()
    son = random.randint(1, 100)

    log_yozish(f"YANGI O'YIN BOSHLANDI - Daraja: {daraja}, Son: {son}")
    print(f"\n{rangli_matn('✅ O‘yin boshlandi!', 'yashil')} Sizda {urinishlar} ta urinish bor.\n")

    taxminlar = []

    for urinish in range(1, urinishlar + 1):
        print(f"🔢 Urinish {urinish}/{urinishlar}")

        try:
            taxmin = int(input("Taxminingiz: "))

            if not 1 <= taxmin <= 100:
                print(rangli_matn("⚠️  1 dan 100 gacha son kiriting!", "sariq"))
                continue

            taxminlar.append(taxmin)
            log_yozish(f"Urinish {urinish}: {taxmin}")

            if taxmin == son:
                print("\n" + "🎉" * 20)
                print(rangli_matn("🏆 TABRIKLAYMAN! Siz yutdingiz!", "yashil"))
                print("🎉" * 20)
                statistika_korsatish(taxminlar, son, True)
                return True

            elif taxmin < son:
                print(rangli_matn("⬆️ Kattaroq son kiriting", "ko'k"))
            else:
                print(rangli_matn("⬇️ Kichikroq son kiriting", "ko'k"))

        except ValueError:
            print(rangli_matn("❌ Faqat raqam kiriting!", "qizil"))

    print(rangli_matn(f"\n💔 Urinishlar tugadi! To‘g‘ri son: {son}", "qizil"))
    statistika_korsatish(taxminlar, son, False)
    return False

def main():
    log_yozish("=" * 50)
    log_yozish("DASTUR ISHGA TUSHDI")

    while True:
        oyun()
        javob = input("\n🔄 Yana o‘ynaysizmi? (h/y): ").lower()
        if javob not in ("h", "ha"):
            print(rangli_matn("👋 Xayr! O‘yin uchun rahmat!", "yashil"))
            log_yozish("DASTUR YOPILDI")
            log_yozish("=" * 50 + "\n")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(rangli_matn("\n👋 O‘yin to‘xtatildi. Xayr!", "sariq"))
        log_yozish("O'YIN TO'XTATILDI (Ctrl+C)")
