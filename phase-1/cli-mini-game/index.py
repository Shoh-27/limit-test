#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import random
import datetime
import json
from pathlib import Path

LOG_FAYL = "oyun_tarix.txt"
STATISTIKA_FAYL = "statistika.json"

class Rang:
    """Terminal ranglari (optimallashtirilgan)"""
    YASHIL = "\033[92m"
    QIZIL = "\033[91m"
    SARIQ = "\033[93m"
    KOK = "\033[94m"
    BINAFSHA = "\033[95m"
    RESET = "\033[0m"
    
    @staticmethod
    def yoz(matn, rang):
        return f"{rang}{matn}{Rang.RESET}"

def log_yozish(xabar):
    """O'yin tarixini faylga yozish (optimallashtirilgan)"""
    try:
        vaqt = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open(LOG_FAYL, "a", encoding="utf-8") as f:
            f.write(f"[{vaqt}] {xabar}\n")
    except Exception as e:
        print(Rang.yoz(f"⚠️ Log xatosi: {e}", Rang.SARIQ))

def statistika_yuklash():
    """Umumiy statistikani yuklash"""
    if Path(STATISTIKA_FAYL).exists():
        try:
            with open(STATISTIKA_FAYL, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            pass
    return {"jami_oyinlar": 0, "yutishlar": 0, "eng_kam_urinish": None, "eng_kop_ball": 0}

def statistika_saqlash(stats):
    """Umumiy statistikani saqlash"""
    try:
        with open(STATISTIKA_FAYL, "w", encoding="utf-8") as f:
            json.dump(stats, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(Rang.yoz(f"⚠️ Statistika saqlash xatosi: {e}", Rang.SARIQ))

def salom():
    """O'yin boshlanishi"""
    print("\n" + "═" * 50)
    print(Rang.yoz("🎮 SON TOPISH O'YINI 🎮", Rang.KOK).center(60))
    print("═" * 50)
    print("\n📌 Qoidalar:")
    print("  • Men 1 dan 100 gacha son o'ylayman")
    print("  • Siz topishga harakat qilasiz")
    print("  • Tezroq topsangiz, ko'proq ball olasiz!")

def qiyinlik_tanlash():
    """Qiyinlik darajasini tanlash (validatsiya yaxshilangan)"""
    print(Rang.yoz("\n🎯 Qiyinlik darajasini tanlang:", Rang.SARIQ))
    variantlar = {
        "1": (15, "Oson", 50),
        "2": (10, "O'rta", 100),
        "3": (6, "Qiyin", 200)
    }
    
    for key, (urinish, nom, ball) in variantlar.items():
        print(f"  {key}️⃣  {nom} ({urinish} ta urinish, maks {ball} ball)")
    
    while True:
        tanlov = input("\nTanlovingiz (1-3): ").strip()
        if tanlov in variantlar:
            return variantlar[tanlov]
        print(Rang.yoz("❌ Faqat 1, 2 yoki 3 kiriting!", Rang.QIZIL))

def maslahat_berish(taxmin, son):
    """Aqlli maslahat tizimi"""
    farq = abs(taxmin - son)
    yonalish = "⬆️ Kattaroq" if taxmin < son else "⬇️ Kichikroq"

    if farq <= 3:
        return Rang.yoz("🔥🔥🔥 Juda YAQIN! " + yonalish, Rang.SARIQ)
    elif farq <= 10:
        return Rang.yoz("🔥 Yaqinsiz! " + yonalish, Rang.SARIQ)
    elif farq <= 25:
        return Rang.yoz(f"{yonalish} bo‘lishi kerak", Rang.KOK)
    else:
        return Rang.yoz(f"{yonalish}roq! Ancha uzoqsiz", Rang.KOK)


def ball_hisoblash(urinish, max_urinish, max_ball):
    """Ball hisoblash tizimi"""
    if urinish == 1:
        return max_ball + 50  # Bonus!
    
    foiz = (max_urinish - urinish + 1) / max_urinish
    return int(max_ball * foiz)

def statistika_korsatish(taxminlar, son, yutdi, ball=0):
    """O'yin statistikasi (kengaytirilgan)"""
    if not taxminlar:
        return
    
    print("\n" + "─" * 50)
    print(Rang.yoz("📊 STATISTIKA:", Rang.KOK))
    print(f"  • Jami urinishlar: {len(taxminlar)}")
    print(f"  • Taxminlaringiz: {', '.join(map(str, taxminlar))}")
    
    if yutdi:
        print(Rang.yoz(f"  • ⭐ Olgan ballingiz: {ball}", Rang.YASHIL))
        if len(taxminlar) == 1:
            print(Rang.yoz("  • 🏆 MUKAMMAL! Birinchi urinishda!", Rang.YASHIL))
    else:
        eng_yaqin = min(taxminlar, key=lambda x: abs(x - son))
        print(f"  • Eng yaqin taxmin: {eng_yaqin} (farq: {abs(eng_yaqin - son)})")
    
    print("─" * 50)

def umumiy_statistika_korsatish(stats):
    """Umumiy statistikani ko'rsatish"""
    print("\n" + Rang.yoz("📈 UMUMIY STATISTIKA:", Rang.BINAFSHA))
    print(f"  • Jami o'yinlar: {stats['jami_oyinlar']}")
    print(f"  • Yutishlar: {stats['yutishlar']}")
    
    if stats['jami_oyinlar'] > 0:
        foiz = (stats['yutishlar'] / stats['jami_oyinlar']) * 100
        print(f"  • Yutish foizi: {foiz:.1f}%")
    
    if stats['eng_kam_urinish']:
        print(f"  • Eng kam urinish: {stats['eng_kam_urinish']}")
    
    print(f"  • Eng ko'p ball: {stats['eng_kop_ball']}")
    print()

def oyun():
    """Asosiy o'yin (optimallashtirilgan)"""
    salom()
    
    urinishlar, daraja, max_ball = qiyinlik_tanlash()
    son = random.randint(1, 100)
    
    log_yozish(f"YANGI O'YIN - Daraja: {daraja}, Son: {son}")
    print(f"\n{Rang.yoz('✅ O\'yin boshlandi!', Rang.YASHIL)} Sizda {urinishlar} ta urinish bor.")
    print(f"💰 Maksimal ball: {max_ball}\n")
    
    taxminlar = []
    
    for urinish in range(1, urinishlar + 1):
        print(f"🔢 Urinish {urinish}/{urinishlar}", end=" ")
        
        try:
            taxmin = int(input("→ Taxminingiz: "))
            
            if not 1 <= taxmin <= 100:
                print(Rang.yoz("⚠️  1-100 oralig'ida kiriting!", Rang.SARIQ))
                continue
            
            if taxmin in taxminlar:
                print(Rang.yoz("⚠️  Bu sonni allaqachon kiritgansiz!", Rang.SARIQ))
                continue
            
            taxminlar.append(taxmin)
            log_yozish(f"Urinish {urinish}: {taxmin}")
            
            if taxmin == son:
                ball = ball_hisoblash(urinish, urinishlar, max_ball)
                print("\n" + "🎉" * 25)
                print(Rang.yoz("🏆 TABRIKLAYMAN! To'g'ri topdingiz!", Rang.YASHIL).center(60))
                print("🎉" * 25)
                statistika_korsatish(taxminlar, son, True, ball)
                
                # Umumiy statistikani yangilash
                stats = statistika_yuklash()
                stats['jami_oyinlar'] += 1
                stats['yutishlar'] += 1
                stats['eng_kop_ball'] = max(stats['eng_kop_ball'], ball)
                
                if not stats['eng_kam_urinish'] or urinish < stats['eng_kam_urinish']:
                    stats['eng_kam_urinish'] = urinish
                
                statistika_saqlash(stats)
                log_yozish(f"YUTISH! Urinishlar: {urinish}, Ball: {ball}")
                return True
            
            print(maslahat_berish(taxmin, son))
            
        except ValueError:
            print(Rang.yoz("❌ Faqat butun son kiriting!", Rang.QIZIL))
            continue
        except KeyboardInterrupt:
            raise
    
    print("\n" + "😢" * 25)
    print(Rang.yoz(f"💔 Urinishlar tugadi! To'g'ri javob: {son}", Rang.QIZIL))
    print("😢" * 25)
    statistika_korsatish(taxminlar, son, False)
    
    # Mag'lubiyatni ham hisoblash
    stats = statistika_yuklash()
    stats['jami_oyinlar'] += 1
    statistika_saqlash(stats)
    log_yozish(f"MAG'LUBIYAT! To'g'ri son: {son}")
    return False

def main():
    """Asosiy dastur"""
    log_yozish("=" * 50)
    log_yozish("DASTUR ISHGA TUSHDI")
    
    # Umumiy statistikani ko'rsatish
    stats = statistika_yuklash()
    if stats['jami_oyinlar'] > 0:
        umumiy_statistika_korsatish(stats)
    
    while True:
        oyun()
        
        javob = input(Rang.yoz("\n🔄 Yana o'ynaysizmi? (h/y): ", Rang.SARIQ)).strip().lower()
        
        if javob not in ("h", "ha"):
            print("\n" + Rang.yoz("👋 Xayr! O'yin uchun rahmat!", Rang.YASHIL))
            umumiy_statistika_korsatish(statistika_yuklash())
            log_yozish("DASTUR YOPILDI")
            log_yozish("=" * 50 + "\n")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n" + Rang.yoz("👋 O'yin to'xtatildi. Xayr!", Rang.SARIQ))
        log_yozish("O'YIN TO'XTATILDI (Ctrl+C)")
        log_yozish("=" * 50 + "\n")