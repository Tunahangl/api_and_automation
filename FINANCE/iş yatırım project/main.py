import requests
from bs4 import BeautifulSoup
import time
import re


class Hisse:
    def __init__(self):
        self.dongu = True

    def program(self):
        secim = self.menu()

        if secim == "1":
            print("Güncel fiyatlar alınıyor.....\n")
            time.sleep(3)
            self.guncelfiyat()

        if secim == "2":
            print("Künye bilgileri alınıyor......\n")
            time.sleep(3)
            self.kunye()

        if secim == "3":
            print("Cari değerler alınıyor.....\n")
            time.sleep(3)
            self.carideger()

        if secim == "4":
            print("Getiri bilgileri alınıyor.....\n")
            time.sleep(3)
            self.getiri()

        if secim == "5":
            print("Endeks ağırlığı alınıyor.....\n")
            time.sleep(3)
            self.dahilendeks()

        if secim == "6":
            print("Otomasyondan çıkılıyor.....\n")
            time.sleep(3)
            self.cikis()

    def menu(self):
        def kontrol(secim):
            if not re.search("^[1-6]$", secim):
                raise Exception("Lütfen 1 ve 6 arasında bir sayı giriniz....")
            elif len(secim) != 1:
                raise Exception("Lütfen 1 ve 6 arasında bir sayı giriniz....")

        while True:
            try:
                secim = input(
                    "Merhabalar\n\nLütfen yapmak istediğiniz işlemi seçin....\n\n1- Güncel Fiyatlar\n2- Künye Bilgileri\n3- Cari Değerler\n4- Getiri Bilgileri\n5- Endeks Ağırlığı\n6- Çıkış\nSeçiminiz: "
                )
                kontrol(secim)
            except Exception as hata:
                print(hata)
                time.sleep(3)
            else:
                break

        return secim

    def guncelfiyat(self):
        while True:
            try:
                sirket = input("Lütfen şirket adını giriniz: ").upper()
                url = "https://www.isyatirim.com.tr/tr-tr/analiz/hisse/Sayfalar/default.aspx"
                response = requests.get(url)
                
                if response.status_code != 200:
                    raise Exception("Web sitesine erişim sağlanamadı.")
                
                parser = BeautifulSoup(response.content, "html.parser")
                sirket_bilgisi = parser.find(
                    "a",
                    {"href": f"/tr-tr/analiz/hisse/Sayfalar/sirket-karti.aspx?hisse={sirket}"}
                )

                if not sirket_bilgisi:
                    raise Exception("Şirket bilgisi bulunamadı. Lütfen geçerli bir şirket kodu girin.")

                fiyat = sirket_bilgisi.parent.parent.find_all("td")
                
                if len(fiyat) < 6:
                    raise Exception("Beklenen fiyat bilgileri bulunamadı. Lütfen daha sonra tekrar deneyin.")
                
                bilgi1 = fiyat[1].string or "Veri Yok"
                bilgi2 = fiyat[2].span.string if fiyat[2].span else "Veri Yok"
                bilgi3 = fiyat[3].string or "Veri Yok"
                bilgi4 = fiyat[4].string or "Veri Yok"
                bilgi5 = fiyat[5].string or "Veri Yok"
                
                print(
                    f"Son Fiyat: {bilgi1}\n"
                    f"Değişim (%): {bilgi2}\n"
                    f"Değişim (TL): {bilgi3}\n"
                    f"Hacim (TL): {bilgi4}\n"
                    f"Hacim (Adet): {bilgi5}"
                )
                break

            except Exception as hata:
                print("Bir hata oluştu:", hata)
        time.sleep(3)

        self.menudon()

    def kunye(self):
        while True:
            try:
                sirket = input("Lütfen şirket adını giriniz: ").upper()
                url = f"https://www.isyatirim.com.tr/tr-tr/analiz/hisse/Sayfalar/sirket-karti.aspx?hisse={sirket}"
                response = requests.get(url)
                
                if response.status_code != 200:
                    raise Exception("Web sitesine erişim sağlanamadı.")
                
                parser = BeautifulSoup(response.content, "html.parser")
                kunye_div = parser.find("div", {"id":"MSOZoneCell_WebPartctl00_ctl58_g_6618a196_7edb_4964_a018_a88cc6875488"})
                
                if not kunye_div:
                    raise Exception("Künye bilgileri bulunamadı.")
                    
                kunye = kunye_div.find_all("tr")
                
                for i in kunye:
                    bilgi1 = i.th.get_text(strip=True) if i.th else "Başlık Yok"
                    bilgi2 = i.td.get_text(strip=True) if i.td else "Veri Yok"
                    print(f"{bilgi1}: {bilgi2}")
                
                break

            except Exception as hata:
                print("Bir hata oluştu:", hata)
        time.sleep(3)

        self.menudon()

    def carideger(self):
        while True:
            try:
                sirket = input("Lütfen şirket adını giriniz: ").upper()
                url = f"https://www.isyatirim.com.tr/tr-tr/analiz/hisse/Sayfalar/sirket-karti.aspx?hisse={sirket}"
                response = requests.get(url)
                
                if response.status_code != 200:
                    raise Exception("Web sitesine erişim sağlanamadı.")
                
                parser = BeautifulSoup(response.content, "html.parser")
                carideger_div = parser.find("div", {"id":"ctl00_ctl58_g_76ae4504_9743_4791_98df_dce2ca95cc0d"})
                
                if not carideger_div:
                    raise Exception("Cari değer bilgileri bulunamadı.")
                    
                carideger = carideger_div.find_all("tr")
                
                for i in carideger:
                    bilgi1 = i.th.get_text(strip=True) if i.th else "Başlık Yok"
                    bilgi2 = i.td.get_text(strip=True) if i.td else "Veri Yok"
                    print(f"{bilgi1}: {bilgi2}")
                
                break

            except Exception as hata:
                print("Bir hata oluştu:", hata)
        time.sleep(3)

        self.menudon()

    def getiri(self):
        while True:
            try:
                sirket = input("Lütfen şirket adını giriniz: ").upper()
                url = f"https://www.isyatirim.com.tr/tr-tr/analiz/hisse/Sayfalar/sirket-karti.aspx?hisse={sirket}"
                response = requests.get(url)
                
                if response.status_code != 200:
                    raise Exception("Web sitesine erişim sağlanamadı.")
                
                parser = BeautifulSoup(response.content, "html.parser")
                getiri_div = parser.find("div", {"id":"ctl00_ctl58_g_aa8fd74f_f3b0_41b2_9767_ea6f3a837982"})
                
                if not getiri_div:
                    raise Exception("Getiri bilgileri bulunamadı.")
                    
                getiri = getiri_div.find("tbody").find_all("tr")
                
                for i in getiri:
                    bilgi = i.find_all("td")
                    if len(bilgi) >= 5:
                        print(f"Birim: {bilgi[0].get_text(strip=True)}, Günlük(%): {bilgi[1].get_text(strip=True)}, Haftalık(%): {bilgi[2].get_text(strip=True)}, Aylık(%): {bilgi[3].get_text(strip=True)}, Yıllık(%): {bilgi[4].get_text(strip=True)}")
                
                break

            except Exception as hata:
                print("Bir hata oluştu:", hata)
        time.sleep(3)

        self.menudon()

    def dahilendeks(self):
        while True:
            try:
                sirket = input("Lütfen şirket adını giriniz: ").upper()
                url = f"https://www.isyatirim.com.tr/tr-tr/analiz/hisse/Sayfalar/sirket-karti.aspx?hisse={sirket}"
                response = requests.get(url)
                
                if response.status_code != 200:
                    raise Exception("Web sitesine erişim sağlanamadı.")
                
                parser = BeautifulSoup(response.content, "html.parser")
                dahilindeks_div = parser.find("div", {"id":"ctl00_ctl58_g_655a851d_3b9f_45b0_a2d4_b287d18715c9"})
                
                if not dahilindeks_div:
                    raise Exception("Endeks bilgileri bulunamadı.")
                    
                dahilindeks1 = dahilindeks_div.find("table").find("tbody").find("tr").find_all("td")
                dahilindeks2 = dahilindeks_div.find("table").find("thead").find("tr").find_all("td")
                
                for i in range(min(3, len(dahilindeks2), len(dahilindeks1))):
                    print(f"{dahilindeks2[i].get_text(strip=True)}: {dahilindeks1[i].get_text(strip=True)}")
                
                break

            except Exception as hata:
                print("Bir hata oluştu:", hata)
        time.sleep(3)

        self.menudon()

    def cikis(self):
        print("Çıkış yapılıyor...")
        self.dongu = False

    def menudon(self):
        while True:
            x = input("Ana menüye dönmek için 7'ye basınız, çıkmak için 6'ya basınız: ")
            if x == "7":
                print("Ana menüye dönülüyor...")
                time.sleep(3)
                self.program()
                break
            elif x == "6":
                self.cikis()
                break
            else:
                print("Lütfen geçerli bir seçim yapınız.")


sistem = Hisse()
while sistem.dongu:
    sistem.program()