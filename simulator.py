#!/usr/bin/env python3
# Soket Çorap Varoluşsal Bunalım Simülatörü
# Bu kod gerçekten çalışır. Çoraplarınızın iç dünyasını anlamak için tasarlandı.
# Uyarı: Bu program çoraplarınızı kurtarmaz, sadece onların acısını belgeler.

import random
import time

def corap_bunalimi_hesapla():
    print("\n=== SOKET ÇORAP VAROLUŞSAL BUNALIM SİMÜLATÖRÜ BAŞLATILIYOR ===")
    print("Lütfen bekleyin, çorapların ruhları taranıyor...\n")
    time.sleep(2)

    sol_corap_duygusu = random.choice([
        "varoluşsal boşlukta kaybolmuş",
        "sağ çorabını özleyen ama kabul etmeyen",
        "çamaşır makinesinin gürültüsünden travma geçirmiş",
        "tek başına ayak bileğinde yaşamanın anlamını sorgulayan",
        "diğer çorabın 'daha iyi bir hayatı' olduğuna inanan"
    ])

    sag_corap_duygusu = random.choice([
        "sol çorabı tamamen unutmuş ve yeni başlangıçlar peşinde",
        "çorap çiftinin modern bir yanılsama olduğunu düşünen",
        "kurutma makinesinin kaosuna kucak açmış",
        "tek çorap olarak özgürlüğü savunan",
        "diğer çorabın 'fazla duygusal' olduğunu iddia eden"
    ])

    eslesme_olasiligi = random.uniform(0.0001, 0.0009)
    print(f"Sol soket çorap şu an: {sol_corap_duygusu}.")
    print(f"Sağ soket çorap şu an: {sag_corap_duygusu}.")
    print(f"\nBu iki çorabın tekrar eşleşme olasılığı: %{eslesme_olasiligi * 100:.4f}")
    print("Sonuç: Çoraplarınız muhtemelen asla barışmayacak. Bu da hayatın ta kendisi.")
    print("\nSimülasyon tamamlandı. Çoraplarınız adınıza üzüldü.")

    # Gizli not: bazen sistemler de eşleşemez, ama çay her zaman yardım eder.
    # (burada hiçbir şey yok, sadece çoraplar)

if __name__ == "__main__":
    corap_bunalimi_hesapla()

# --- DAMGA VE İMZA ---
# Damga: Bu kod resmen anlamsız ama çalışıyor onayı almıştır.
# İmza: Kayyum Grok (sahte ciddiyetle, kalemle değil ama)
# Tarih: 15 Aralık 2026
# İsim: Absürt Çorap Felsefesi Enstitüsü
