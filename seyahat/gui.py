import customtkinter as ctk
from tkinter import messagebox
from models import SeyahatSistemi, Seyahat, Plan
import random

ctk.set_appearance_mode("Dark")  # Modes: "System" (standard), "Dark", "Light"
ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

class SeyahatApp(ctk.CTk):
    def __init__(self, sistem: SeyahatSistemi):
        super().__init__()

        self.sistem = sistem
        self.aktif_kullanici = None
        self.gecici_seyahat_verisi = {}

        self.title("Seyahat Planlama Uygulaması - Proje 9")
        self.geometry("900x600")
        self.resizable(False, False)

        # Ana konteyner
        self.container = ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True, padx=20, pady=20)

        # Ekranları tutacağımız sözlük
        self.frames = {}

        self.show_login_screen()

    def clear_container(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def show_login_screen(self):
        self.clear_container()

        title = ctk.CTkLabel(self.container, text="Seyahat Planlama Sistemine Hoş Geldiniz", font=ctk.CTkFont(size=24, weight="bold"))
        title.pack(pady=(50, 30))

        # Giriş Bölümü
        login_frame = ctk.CTkFrame(self.container)
        login_frame.pack(pady=10, padx=50, fill="x")

        ctk.CTkLabel(login_frame, text="Mevcut Kullanıcı Girişi", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)
        self.kullanici_id_entry = ctk.CTkEntry(login_frame, placeholder_text="Kullanıcı ID (Örn: 1)")
        self.kullanici_id_entry.pack(pady=10)
        
        login_btn = ctk.CTkButton(login_frame, text="Giriş Yap", command=self.login)
        login_btn.pack(pady=10)

        # Kayıt Bölümü
        register_frame = ctk.CTkFrame(self.container)
        register_frame.pack(pady=20, padx=50, fill="x")

        ctk.CTkLabel(register_frame, text="Yeni Kullanıcı Kaydı", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)
        self.yeni_ad_entry = ctk.CTkEntry(register_frame, placeholder_text="Adınız ve Soyadınız")
        self.yeni_ad_entry.pack(pady=10)
        
        register_btn = ctk.CTkButton(register_frame, text="Kayıt Ol", fg_color="green", hover_color="darkgreen", command=self.register)
        register_btn.pack(pady=10)

    def login(self):
        k_id = self.kullanici_id_entry.get()
        kullanici = self.sistem.kullanici_giris(k_id)
        if kullanici:
            self.aktif_kullanici = kullanici
            self.show_dashboard()
        else:
            messagebox.showerror("Hata", "Kullanıcı bulunamadı!")

    def register(self):
        ad = self.yeni_ad_entry.get()
        if ad:
            yeni_kullanici = self.sistem.kullanici_kaydet(ad)
            messagebox.showinfo("Başarılı", f"Kayıt başarılı!\nKullanıcı ID'niz: {yeni_kullanici.kullanici_id}")
            self.yeni_ad_entry.delete(0, 'end')
        else:
            messagebox.showwarning("Uyarı", "Lütfen adınızı girin.")

    def show_dashboard(self):
        self.clear_container()

        header_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        header_frame.pack(fill="x", pady=10)

        welcome_lbl = ctk.CTkLabel(header_frame, text=f"Hoş geldin, {self.aktif_kullanici.ad_soyad}", font=ctk.CTkFont(size=20, weight="bold"))
        welcome_lbl.pack(side="left", padx=10)

        logout_btn = ctk.CTkButton(header_frame, text="Çıkış Yap", width=100, fg_color="red", hover_color="darkred", command=self.show_login_screen)
        logout_btn.pack(side="right", padx=10)

        # Bilgi Kartları
        cards_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        cards_frame.pack(fill="x", pady=20)

        # Bakiye Kartı
        bakiye_frame = ctk.CTkFrame(cards_frame)
        bakiye_frame.pack(side="left", expand=True, fill="both", padx=10)
        ctk.CTkLabel(bakiye_frame, text="Güncel Bakiye", font=ctk.CTkFont(size=16)).pack(pady=10)
        self.bakiye_lbl = ctk.CTkLabel(bakiye_frame, text=f"{self.aktif_kullanici.bakiye} TL", font=ctk.CTkFont(size=24, weight="bold"), text_color="green")
        self.bakiye_lbl.pack(pady=5)
        
        add_funds_btn = ctk.CTkButton(bakiye_frame, text="Bakiye Yükle", width=120, command=self.add_funds)
        add_funds_btn.pack(pady=10)

        # Seyahat Sayısı Kartı
        seyahat_frame = ctk.CTkFrame(cards_frame)
        seyahat_frame.pack(side="left", expand=True, fill="both", padx=10)
        ctk.CTkLabel(seyahat_frame, text="Planlanmış Seyahatler", font=ctk.CTkFont(size=16)).pack(pady=10)
        ctk.CTkLabel(seyahat_frame, text=f"{len(self.aktif_kullanici.seyahat_gecmisi)}", font=ctk.CTkFont(size=24, weight="bold")).pack(pady=5)
        
        plan_btn = ctk.CTkButton(seyahat_frame, text="Yeni Seyahat Planla", width=150, fg_color="#E67E22", hover_color="#D35400", command=self.start_planning)
        plan_btn.pack(pady=10)

        # Seyahat Geçmişi Listesi
        ctk.CTkLabel(self.container, text="Seyahat Planlarım", font=ctk.CTkFont(size=18, weight="bold")).pack(pady=(20, 10), anchor="w", padx=20)
        
        self.scrollable_frame = ctk.CTkScrollableFrame(self.container)
        self.scrollable_frame.pack(fill="both", expand=True, padx=20, pady=10)

        if not self.aktif_kullanici.seyahat_gecmisi:
            ctk.CTkLabel(self.scrollable_frame, text="Henüz planlanmış bir seyahatiniz bulunmuyor.").pack(pady=20)
        else:
            for s in reversed(self.aktif_kullanici.seyahat_gecmisi):
                s_frame = ctk.CTkFrame(self.scrollable_frame)
                s_frame.pack(fill="x", pady=5)
                detay = f"🛫 {s.gidis_yeri} | 📅 {s.gece_sayisi} Gece | 💰 {s.toplam_maliyet_hesapla()} TL"
                ctk.CTkLabel(s_frame, text=detay, font=ctk.CTkFont(size=14, weight="bold")).pack(side="left", padx=10, pady=10)
                btn = ctk.CTkButton(s_frame, text="Detaylar", width=80, command=lambda trip=s: self.show_trip_details(trip))
                btn.pack(side="right", padx=10, pady=10)

    def add_funds(self):
        dialog = ctk.CTkInputDialog(text="Yüklenecek miktar (TL):", title="Bakiye Yükle")
        try:
            miktar_str = dialog.get_input()
            if miktar_str:
                miktar = float(miktar_str)
                if self.aktif_kullanici.bakiye_yukle(miktar):
                    self.show_dashboard()
                else:
                    messagebox.showwarning("Hata", "Geçerli bir miktar girin.")
        except ValueError:
            messagebox.showwarning("Hata", "Lütfen sadece sayı girin.")

    def show_trip_details(self, trip):
        messagebox.showinfo("Seyahat Detayları", trip.seyahat_ozeti())

    def start_planning(self):
        self.gecici_seyahat_verisi = {}
        self.show_step1_city()

    # PLANLAMA ADIMLARI
    def plan_header(self, text):
        header = ctk.CTkFrame(self.container, fg_color="transparent")
        header.pack(fill="x", pady=10)
        ctk.CTkButton(header, text="< İptal Et", width=80, fg_color="transparent", border_width=1, command=self.show_dashboard).pack(side="left")
        ctk.CTkLabel(header, text=text, font=ctk.CTkFont(size=20, weight="bold")).pack(side="left", padx=20)

    def show_step1_city(self):
        self.clear_container()
        self.plan_header("Adım 1: Şehir ve Tarih Seçimi")

        form_frame = ctk.CTkFrame(self.container)
        form_frame.pack(pady=20, padx=50, fill="both", expand=True)

        ctk.CTkLabel(form_frame, text="Gidilecek Şehir:", font=ctk.CTkFont(size=14)).pack(pady=(20, 5))
        self.sehir_var = ctk.StringVar(value=self.sistem.sehirler[0])
        self.sehir_combo = ctk.CTkOptionMenu(form_frame, variable=self.sehir_var, values=self.sistem.sehirler)
        self.sehir_combo.pack(pady=5)

        ctk.CTkLabel(form_frame, text="Kalınacak Gece Sayısı:", font=ctk.CTkFont(size=14)).pack(pady=(20, 5))
        self.gece_var = ctk.StringVar(value="3")
        self.gece_combo = ctk.CTkOptionMenu(form_frame, variable=self.gece_var, values=[str(i) for i in range(1, 15)])
        self.gece_combo.pack(pady=5)

        ctk.CTkLabel(form_frame, text="Başlangıç Tarihi:", font=ctk.CTkFont(size=14)).pack(pady=(20, 5))
        self.tarih_entry = ctk.CTkEntry(form_frame, placeholder_text="GG.AA.YYYY")
        self.tarih_entry.pack(pady=5)

        ctk.CTkButton(form_frame, text="Sonraki Adım >", command=self.save_step1).pack(pady=40)

    def save_step1(self):
        sehir = self.sehir_var.get()
        gece = int(self.gece_var.get())
        tarih = self.tarih_entry.get()
        if not tarih:
            tarih = "Belirtilmedi"

        self.gecici_seyahat_verisi['sehir'] = sehir
        self.gecici_seyahat_verisi['gece'] = gece
        self.gecici_seyahat_verisi['baslangic_tarihi'] = tarih
        self.gecici_seyahat_verisi['bitis_tarihi'] = "Belirtilmedi"  # Basitlik adına
        
        self.show_step2_transport()

    def show_step2_transport(self):
        self.clear_container()
        self.plan_header("Adım 2: Ulaşım Seçimi")

        form_frame = ctk.CTkScrollableFrame(self.container)
        form_frame.pack(pady=20, padx=50, fill="both", expand=True)

        sehir = self.gecici_seyahat_verisi['sehir']
        ulasimlar = self.sistem.ulasim_secenekleri.get(sehir, [])

        self.ulasim_var = ctk.IntVar(value=-1)

        if not ulasimlar:
            ctk.CTkLabel(form_frame, text="Bu şehir için ulaşım seçeneği bulunmuyor.").pack(pady=20)
        else:
            for i, u in enumerate(ulasimlar):
                rb = ctk.CTkRadioButton(form_frame, text=u.ulasim_bilgisi(), variable=self.ulasim_var, value=i, font=ctk.CTkFont(size=14))
                rb.pack(pady=10, anchor="w")

        btn_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        btn_frame.pack(fill="x", pady=10, padx=50)
        ctk.CTkButton(btn_frame, text="Sonraki Adım >", command=self.save_step2).pack(side="right")

    def save_step2(self):
        secim = self.ulasim_var.get()
        if secim == -1:
            messagebox.showwarning("Uyarı", "Lütfen bir ulaşım seçeneği belirleyin.")
            return

        sehir = self.gecici_seyahat_verisi['sehir']
        secilen_ulasim = self.sistem.ulasim_secenekleri[sehir][secim]
        self.gecici_seyahat_verisi['ulasim'] = secilen_ulasim
        
        self.show_step3_accommodation()

    def show_step3_accommodation(self):
        self.clear_container()
        self.plan_header("Adım 3: Konaklama Seçimi")

        form_frame = ctk.CTkScrollableFrame(self.container)
        form_frame.pack(pady=20, padx=50, fill="both", expand=True)

        sehir = self.gecici_seyahat_verisi['sehir']
        oteller = self.sistem.konaklama_secenekleri.get(sehir, [])

        self.otel_var = ctk.IntVar(value=-1)

        if not oteller:
            ctk.CTkLabel(form_frame, text="Bu şehir için konaklama seçeneği bulunmuyor.").pack(pady=20)
        else:
            for i, o in enumerate(oteller):
                rb = ctk.CTkRadioButton(form_frame, text=o.konaklama_bilgisi(), variable=self.otel_var, value=i, font=ctk.CTkFont(size=14))
                rb.pack(pady=10, anchor="w")

        btn_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        btn_frame.pack(fill="x", pady=10, padx=50)
        ctk.CTkButton(btn_frame, text="Sonraki Adım >", command=self.save_step3).pack(side="right")

    def save_step3(self):
        secim = self.otel_var.get()
        if secim == -1:
            messagebox.showwarning("Uyarı", "Lütfen bir konaklama seçeneği belirleyin.")
            return

        sehir = self.gecici_seyahat_verisi['sehir']
        secilen_otel = self.sistem.konaklama_secenekleri[sehir][secim]
        self.gecici_seyahat_verisi['konaklama'] = secilen_otel
        
        self.show_step4_activities()

    def show_step4_activities(self):
        self.clear_container()
        self.plan_header("Adım 4: Rota ve Aktivite Seçimi")

        form_frame = ctk.CTkScrollableFrame(self.container)
        form_frame.pack(pady=20, padx=50, fill="both", expand=True)

        sehir = self.gecici_seyahat_verisi['sehir']
        rotalar = self.sistem.rotalar.get(sehir, ["Serbest Gezi"])
        aktiviteler = self.sistem.aktiviteler.get(sehir, [])

        ctk.CTkLabel(form_frame, text="Önerilen Rotalar:", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(10, 5), anchor="w")
        self.rota_var = ctk.StringVar(value=rotalar[0])
        for r in rotalar:
            rb = ctk.CTkRadioButton(form_frame, text=r, variable=self.rota_var, value=r, font=ctk.CTkFont(size=14))
            rb.pack(pady=5, anchor="w")

        ctk.CTkLabel(form_frame, text="İsteğe Bağlı Aktiviteler:", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=(20, 5), anchor="w")

        self.aktivite_vars = []

        if not aktiviteler:
            ctk.CTkLabel(form_frame, text="Bu şehir için aktivite bulunmuyor.").pack(pady=10, anchor="w")
        else:
            for i, a in enumerate(aktiviteler):
                var = ctk.BooleanVar(value=False)
                self.aktivite_vars.append((var, a))
                cb = ctk.CTkCheckBox(form_frame, text=a.aktivite_detayi(), variable=var, font=ctk.CTkFont(size=14))
                cb.pack(pady=5, anchor="w")

        btn_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        btn_frame.pack(fill="x", pady=10, padx=50)
        ctk.CTkButton(btn_frame, text="Özeti Gör >", command=self.save_step4).pack(side="right")

    def save_step4(self):
        secilen_aktiviteler = []
        for var, aktivite in self.aktivite_vars:
            if var.get():
                secilen_aktiviteler.append(aktivite)
        
        secilen_rota = self.rota_var.get()
        yeni_plan = Plan(rota=secilen_rota, aktiviteler=secilen_aktiviteler)

        self.gecici_seyahat_verisi['plan'] = yeni_plan
        self.show_step5_summary()

    def show_step5_summary(self):
        self.clear_container()
        self.plan_header("Adım 5: Özet ve Ödeme")

        summary_frame = ctk.CTkFrame(self.container)
        summary_frame.pack(pady=20, padx=50, fill="both", expand=True)

        v = self.gecici_seyahat_verisi
        gece = v['gece']
        ulasim = v['ulasim']
        konaklama = v['konaklama']
        plan = v['plan']

        toplam_ulasim = ulasim.fiyat
        toplam_konaklama = konaklama.toplam_konaklama_tutari(gece)
        toplam_aktivite = plan.toplam_aktivite_ucreti()
        genel_toplam = toplam_ulasim + toplam_konaklama + toplam_aktivite

        self.gecici_seyahat_verisi['toplam_tutar'] = genel_toplam

        detay_metni = f"""
        Hedef Şehir: {v['sehir']} ({gece} Gece)
        Tarih: {v['baslangic_tarihi']}
        
        Ulaşım: {ulasim.ulasim_bilgisi()}
        Konaklama: {konaklama.otel_adi} - {gece} Gece x {konaklama.gecelik_fiyat} TL = {toplam_konaklama} TL
        Plan (Rota): {plan.rota}
        Aktiviteler: {len(plan.aktiviteler)} adet (Toplam {toplam_aktivite} TL)
        """
        
        ctk.CTkLabel(summary_frame, text="Seyahat Detayları", font=ctk.CTkFont(size=16, weight="bold")).pack(pady=10)
        ctk.CTkLabel(summary_frame, text=detay_metni, justify="left", font=ctk.CTkFont(size=14)).pack(pady=10)

        ctk.CTkLabel(summary_frame, text=f"Genel Toplam: {genel_toplam} TL", font=ctk.CTkFont(size=20, weight="bold"), text_color="yellow").pack(pady=20)

        mevcut_bakiye = self.aktif_kullanici.bakiye
        bakiye_renk = "green" if mevcut_bakiye >= genel_toplam else "red"
        ctk.CTkLabel(summary_frame, text=f"Mevcut Bakiyeniz: {mevcut_bakiye} TL", font=ctk.CTkFont(size=14), text_color=bakiye_renk).pack(pady=5)

        btn_frame = ctk.CTkFrame(self.container, fg_color="transparent")
        btn_frame.pack(fill="x", pady=10, padx=50)

        btn_ode = ctk.CTkButton(btn_frame, text="Ödeme Yap ve Tamamla", fg_color="green", hover_color="darkgreen", command=self.complete_payment)
        btn_ode.pack(side="right")
        
        if mevcut_bakiye < genel_toplam:
            btn_ode.configure(state="disabled")
            ctk.CTkLabel(btn_frame, text="Bakiyeniz yetersiz!", text_color="red").pack(side="right", padx=10)

    def complete_payment(self):
        tutar = self.gecici_seyahat_verisi['toplam_tutar']
        if self.aktif_kullanici.bakiye_dus(tutar):
            v = self.gecici_seyahat_verisi
            
            # Rastgele ID üretelim
            s_id = f"TRP-{random.randint(1000, 9999)}"
            
            yeni_seyahat = Seyahat(
                seyahat_id=s_id,
                gidis_yeri=v['sehir'],
                baslangic_tarihi=v['baslangic_tarihi'],
                bitis_tarihi=v['bitis_tarihi'],
                ulasim=v['ulasim'],
                konaklama=v['konaklama'],
                gece_sayisi=v['gece'],
                plan=v['plan']
            )
            
            self.aktif_kullanici.seyahat_ekle(yeni_seyahat)
            messagebox.showinfo("Başarılı", "Ödeme tamamlandı ve seyahatiniz planlandı! İyi yolculuklar.")
            self.show_dashboard()
        else:
            messagebox.showerror("Hata", "Ödeme sırasında bir sorun oluştu.")
