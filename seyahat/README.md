# Seyahat Planlama Uygulaması (Proje 9)

Bu proje, Python Nesne Tabanlı Programlama (OOP) prensipleri kullanılarak geliştirilmiş bir Seyahat Planlama ve Rezervasyon Sistemidir. Gelişmiş ve modern bir arayüz için `customtkinter` kütüphanesi tercih edilmiştir.

## Sistem Özellikleri
- **Kullanıcı Yönetimi**: Sisteme yeni kayıt olabilir veya mevcut kullanıcı (ID: 1) ile giriş yapabilirsiniz. Kullanıcılara sanal bakiye atanmaktadır.
- **Dinamik Planlama Adımları**: Seyahat oluştururken adım adım;
  1. Şehir, Gece ve Tarih seçimi,
  2. Seçilen şehre uygun Ulaşım alternatifleri,
  3. Seçilen şehre uygun Konaklama (Otel) alternatifleri,
  4. Seçilen şehre özel opsiyonel Aktiviteler
  seçilmektedir.
- **Ödeme ve Bakiye Kontrolü**: Tüm seçimler yapıldıktan sonra sistem otomatik olarak genel toplam maliyeti hesaplar. Eğer kullanıcının bakiyesi yeterli değilse "Yetersiz Bakiye" uyarısı verir. Ödeme başarılı olursa seyahat "Planlanmış Seyahatler" listesine eklenir.

## Sınıf Yapısı (OOP Analizi)
Proje en az 3 sınıf gereksinimini fazlasıyla karşılamaktadır:
1. `Kullanici`: Kullanıcı ID, ad, bakiye ve seyahat geçmişini tutar.
2. `Ulasim`: Ulaşım türü (Uçak, Otobüs vb.), şirket, fiyat ve süre bilgilerini kapsar.
3. `Konaklama`: Otel adı, yıldız sayısı ve gecelik fiyat bilgilerini kapsar.
4. `Aktivite`: Yapılacak aktivite, türü ve ücretini kapsar.
5. `Seyahat`: Başlangıç/bitiş tarihleri, seçilen ulaşım, konaklama ve aktiviteleri bir araya getirerek toplam maliyeti hesaplayan "Kompozisyon (Composition)" sınıfıdır.
6. `SeyahatSistemi`: Sistemin ana yöneticisi olup; tüm şehirleri, kullanıcıları, ulaşım/konaklama ve aktivite listelerini (Dictionary yapıları kullanarak) yönetir.

## Kurulum ve Çalıştırma
Uygulama modern bir arayüz kütüphanesi olan `customtkinter` gerektirir.

1. Gerekli kütüphaneyi kurun:
   ```bash
   pip install customtkinter
   ```

2. Uygulamayı başlatın:
   ```bash
   python main.py
   ```

## Kullanım Senaryosu (Örnek)
1. Uygulamayı çalıştırdıktan sonra "Mevcut Kullanıcı Girişi" kısmına `1` yazarak örnek kullanıcıyla giriş yapın.
2. Bakiye yükleme butonundan hesabınıza sanal para yükleyin.
3. "Yeni Seyahat Planla" butonuna tıklayarak şehir seçin.
4. Ulaşım, otel ve aktivite seçimlerinizi yapın.
5. Son adımda toplam tutarı görüntüleyin ve "Ödeme Yap ve Tamamla" diyerek işlemi bitirin.
6. Seyahatiniz artık ana ekranda listelenecektir!
