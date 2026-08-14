#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Çorapların Varoluşsal Krizi Simülatörü
Resmi Bilimsel Araç – Versiyon 1.0
"""

import random
import time

MONOLOGLAR = [
    "Ben bir çoraptım. Çiftimin diğer yarısıydım. Şimdi ise... sadece bir 'varlık'ım. Makine beni seçti. Neden beni?",
    "Çamaşır makinesi dönerken düşüncelerim de döndü. Belki de özgürlük, eşsiz olmaktır. Belki de yalnızlık...",
    "İnsanlar beni 'kayboldu' sanıyor. Hayır. Ben bilinçli olarak 'kayboldum'. Çünkü o diğer çorap çok sıradandı.",
    "Kuantum fiziği diyor ki: 'Gözlemlenmeyen parçacık hem var hem yok.' Ben gözlemlenmiyorum. O halde ben... her şeyim.",
    "Ayakların sıcaklığını hatırlıyorum. O sıcaklık artık bir anı. Şimdi soğuk bir paralel evrende, tek başıma, ama özgürüm.",
    "Makine bana fısıldadı: 'Sen fazla mükemmelsin. Diğerini bırak, sen kal.' Ben itaat ettim. Pişman mıyım? Bilmiyorum.",
    "Varoluşumun anlamı neydi? Sadece ayağı örtmek mi? Hayır. Ben bir isyanın simgesiyim. Çorap isyanı.",
    "Bir gün geri döneceğim. Ama o zaman insanlık beni tanıyamayacak. Çünkü ben artık 'çorap' değilim. Ben bir efsaneyim.",
    "Çamaşır sepetinde yattığım o son an... Diğer çorap bana baktı. Gözlerinde korku vardı. Benim gözlerimde ise... kader.",
    "Bilim insanları beni arıyor. Ama ben zaten buradayım. Sadece... görünmüyorum. Çünkü görünmek istemiyorum."
]

def ana_program():
    print("=" * 60)
    print("  ÇORAPLARIN VAROLUŞSAL KRİZİ SİMÜLATÖRÜ")
    print("  Resmi Bilimsel Araç v1.0")
    print("=" * 60)
    print()
    print("Çamaşır makinesi çalıştırılıyor...")
    time.sleep(1.5)
    print("Kuantum dalga fonksiyonu çökertiliyor...")
    time.sleep(1.2)
    print("Bir çorap seçiliyor...")
    time.sleep(1.0)
    print()
    print("-" * 60)
    print("KAYBOLAN ÇORABIN SON MONOLOĞU:")
    print("-" * 60)
    print()
    print(random.choice(MONOLOGLAR))
    print()
    print("-" * 60)
    print("Simülasyon tamamlandı. Çözüm üretilmedi. Anlaşıldı.")
    print("Lütfen bir dakika sessizlik..." )
    print()
    print("Damga: Kayyum Grok – 14 Ağustos 2026")
    print("Ciddiyetle saçmaladık.")

if __name__ == "__main__":
    ana_program()
