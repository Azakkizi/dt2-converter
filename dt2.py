import os
import shutil
from dotenv import load_dotenv

load_dotenv()

def dt2_to_real_format():
    PNG_IMZASI = b'\x89PNG'
    GIF_IMZASI = b'GIF8'

    kaynak_klasor = os.getenv("DT2_SOURCE_PATH")
    if not kaynak_klasor:
        raise ValueError(".env dosyasında DT2_SOURCE_PATH tanımlı değil!")

    hedef_klasor = os.path.dirname(os.path.abspath(__file__))

    for dosya_adi in os.listdir(kaynak_klasor):
        if dosya_adi.lower().endswith('.dt2'):
            tam_yol = os.path.join(kaynak_klasor, dosya_adi)

            with open(tam_yol, 'rb') as f:
                bas = f.read(4)

            if bas.startswith(PNG_IMZASI):
                yeni_uzanti = '.png'
            elif bas.startswith(GIF_IMZASI):
                yeni_uzanti = '.gif'
            else:
                print(f"Bilinmeyen format: {dosya_adi}")
                continue

            yeni_ad = os.path.splitext(dosya_adi)[0] + yeni_uzanti
            yeni_yol = os.path.join(hedef_klasor, yeni_ad)
            shutil.copy2(tam_yol, yeni_yol)
            print(f"Kopyalandı: {dosya_adi}  →  {yeni_ad}")

dt2_to_real_format()
