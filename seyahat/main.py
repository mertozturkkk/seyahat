from models import SeyahatSistemi
from gui import SeyahatApp

def main():
    # Seyahat sistemini oluştur ve örnek verileri yükle
    sistem = SeyahatSistemi()
    sistem.ornek_verileri_yukle()

    # Arayüzü başlat
    app = SeyahatApp(sistem)
    app.mainloop()

if __name__ == "__main__":
    main()
