import json
import os

class Kullanici:
    def __init__(self, kullanici_id, ad_soyad, bakiye=0.0):
        self.kullanici_id = kullanici_id
        self.ad_soyad = ad_soyad
        self.bakiye = bakiye
        self.seyahat_gecmisi = []  # Seyahat objeleri listesi

    def bakiye_yukle(self, miktar):
        if miktar > 0:
            self.bakiye += miktar
            return True
        return False

    def bakiye_dus(self, miktar):
        if self.bakiye >= miktar:
            self.bakiye -= miktar
            return True
        return False

    def seyahat_ekle(self, seyahat):
        self.seyahat_gecmisi.append(seyahat)

    def seyahatleri_listele(self):
        return [s.seyahat_ozeti() for s in self.seyahat_gecmisi]

class Ulasim:
    def __init__(self, ulasim_id, tur, sirket, fiyat, sure):
        self.ulasim_id = ulasim_id
        self.tur = tur
        self.sirket = sirket
        self.fiyat = fiyat
        self.sure = sure

    def ulasim_bilgisi(self):
        return f"{self.sirket} ({self.tur}) - {self.sure} - {self.fiyat} TL"

class Konaklama:
    def __init__(self, konaklama_id, otel_adi, yildiz_sayisi, gecelik_fiyat):
        self.konaklama_id = konaklama_id
        self.otel_adi = otel_adi
        self.yildiz_sayisi = yildiz_sayisi
        self.gecelik_fiyat = gecelik_fiyat

    def konaklama_bilgisi(self):
        return f"{self.otel_adi} ({self.yildiz_sayisi} Yıldız) - {self.gecelik_fiyat} TL/Gece"

    def toplam_konaklama_tutari(self, gece_sayisi):
        return self.gecelik_fiyat * gece_sayisi

class Aktivite:
    def __init__(self, aktivite_id, ad, tur, sure, ucret):
        self.aktivite_id = aktivite_id
        self.ad = ad
        self.tur = tur
        self.sure = sure
        self.ucret = ucret

    def aktivite_detayi(self):
        return f"{self.ad} ({self.tur}) - {self.sure} - {self.ucret} TL"

class Plan:
    def __init__(self, rota, aktiviteler=None):
        self.rota = rota
        self.aktiviteler = aktiviteler if aktiviteler else []

    def plan_ozeti(self):
        akt_isimleri = ", ".join([a.ad for a in self.aktiviteler]) if self.aktiviteler else "Yok"
        return f"Rota: {self.rota}\nAktiviteler: {akt_isimleri}"

    def toplam_aktivite_ucreti(self):
        return sum(a.ucret for a in self.aktiviteler)

class Seyahat:
    def __init__(self, seyahat_id, gidis_yeri, baslangic_tarihi, bitis_tarihi, ulasim, konaklama, gece_sayisi, plan=None):
        self.seyahat_id = seyahat_id
        self.gidis_yeri = gidis_yeri
        self.baslangic_tarihi = baslangic_tarihi
        self.bitis_tarihi = bitis_tarihi
        self.ulasim = ulasim
        self.konaklama = konaklama
        self.gece_sayisi = gece_sayisi
        self.plan = plan

    def toplam_maliyet_hesapla(self):
        toplam = 0
        if self.ulasim:
            toplam += self.ulasim.fiyat
        if self.konaklama:
            toplam += self.konaklama.toplam_konaklama_tutari(self.gece_sayisi)
        if self.plan:
            toplam += self.plan.toplam_aktivite_ucreti()
        return toplam

    def seyahat_ozeti(self):
        plan_bilgisi = self.plan.plan_ozeti() if self.plan else "Plan Eklenmedi"
        ozet = (f"Hedef: {self.gidis_yeri}\n"
                f"Tarih: {self.baslangic_tarihi} - {self.bitis_tarihi} ({self.gece_sayisi} Gece)\n"
                f"Ulaşım: {self.ulasim.sirket if self.ulasim else 'Seçilmedi'}\n"
                f"Konaklama: {self.konaklama.otel_adi if self.konaklama else 'Seçilmedi'}\n"
                f"{plan_bilgisi}\n"
                f"Toplam Maliyet: {self.toplam_maliyet_hesapla()} TL")
        return ozet

class SeyahatSistemi:
    def __init__(self):
        self.kullanicilar = {}  # kullanici_id: Kullanici
        self.sehirler = ["Paris", "Roma", "Tokyo", "New York", "Londra"]
        
        # Hedef şehre göre ulaşım seçenekleri
        self.ulasim_secenekleri = {
            "Paris": [Ulasim(1, "Uçak", "THY", 5000, "3 Saat"), Ulasim(2, "Uçak", "Pegasus", 3500, "3.5 Saat")],
            "Roma": [Ulasim(3, "Uçak", "Alitalia", 4000, "2.5 Saat"), Ulasim(4, "Uçak", "THY", 4500, "2.5 Saat")],
            "Tokyo": [Ulasim(5, "Uçak", "Qatar Airways", 25000, "16 Saat"), Ulasim(6, "Uçak", "ANA", 30000, "13 Saat")],
            "New York": [Ulasim(7, "Uçak", "THY", 20000, "11 Saat"), Ulasim(8, "Uçak", "Lufthansa", 18000, "14 Saat")],
            "Londra": [Ulasim(9, "Uçak", "British Airways", 6000, "4 Saat"), Ulasim(10, "Uçak", "THY", 6500, "4 Saat")]
        }
        
        # Hedef şehre göre konaklama seçenekleri
        self.konaklama_secenekleri = {
            "Paris": [Konaklama(1, "Eiffel View Hotel", 5, 3000), Konaklama(2, "Le Petit Hostel", 2, 800)],
            "Roma": [Konaklama(3, "Colosseum Resort", 4, 2500), Konaklama(4, "Roma City Inn", 3, 1200)],
            "Tokyo": [Konaklama(5, "Capsule Hotel Tokyo", 2, 500), Konaklama(6, "Shinjuku Grand", 5, 5000)],
            "New York": [Konaklama(7, "Manhattan Suites", 4, 4000), Konaklama(8, "Brooklyn Backpackers", 1, 900)],
            "Londra": [Konaklama(9, "Hyde Park Hotel", 5, 4500), Konaklama(10, "London Budget Inn", 2, 1100)]
        }
        
        # Hedef şehre göre aktiviteler
        self.aktiviteler = {
            "Paris": [Aktivite(1, "Eyfel Kulesi Turu", "Gezi", "3 Saat", 1500), Aktivite(2, "Louvre Müzesi", "Kültür", "4 Saat", 1200)],
            "Roma": [Aktivite(3, "Kolezyum Turu", "Tarih", "2 Saat", 1000), Aktivite(4, "Vatikan Ziyareti", "Kültür", "3 Saat", 1800)],
            "Tokyo": [Aktivite(5, "Fuji Dağı Turu", "Doğa", "1 Gün", 4000), Aktivite(6, "Sushi Yapım Atölyesi", "Gastronomi", "2 Saat", 2500)],
            "New York": [Aktivite(7, "Özgürlük Heykeli", "Gezi", "4 Saat", 2000), Aktivite(8, "Broadway Şovu", "Eğlence", "3 Saat", 3500)],
            "Londra": [Aktivite(9, "London Eye", "Gezi", "1 Saat", 1600), Aktivite(10, "British Museum", "Kültür", "Yarım Gün", 500)]
        }
        
        # Hedef şehre göre örnek rotalar
        self.rotalar = {
            "Paris": ["Şehir Merkezi -> Eyfel -> Seine Nehri", "Montmartre -> Sacre Coeur -> Louvre"],
            "Roma": ["Kolezyum -> Roma Forumu -> Palatino Tepesi", "Vatikan -> Navona Meydanı -> Pantheon"],
            "Tokyo": ["Shibuya -> Harajuku -> Shinjuku", "Asakusa -> Ueno -> Akihabara"],
            "New York": ["Times Meydanı -> Central Park -> 5th Ave", "Özgürlük Heykeli -> Wall Street -> Brooklyn"],
            "Londra": ["Big Ben -> London Eye -> Thames", "British Museum -> Soho -> Covent Garden"]
        }

    def kullanici_kaydet(self, ad_soyad):
        yeni_id = str(len(self.kullanicilar) + 1)
        yeni_kullanici = Kullanici(yeni_id, ad_soyad)
        self.kullanicilar[yeni_id] = yeni_kullanici
        return yeni_kullanici

    def kullanici_giris(self, kullanici_id):
        return self.kullanicilar.get(kullanici_id)

    def ornek_verileri_yukle(self):
        # Varsayılan bir kullanıcı oluşturalım
        k = self.kullanici_kaydet("Mert")
        k.bakiye_yukle(50000)
