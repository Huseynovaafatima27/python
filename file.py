
import qrcode

print("===== QR KOD GENERATORU =====")

# İstifadəçidən məlumatı alırıq
melumat = input("QR koda çevirmək istədiyiniz məlumatı daxil edin: ")

# QR kod yaradırıq
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4
)

# Məlumatı QR koda əlavə edirik
qr.add_data(melumat)
qr.make(fit=True)

# QR kodun şəklini yaradırıq
sekil = qr.make_image(
    fill_color="black",
    back_color="white"
)

# Şəkli yadda saxlayırıq
sekil.save("qr_kod.png")

print("QR kod uğurla yaradıldı!")
print("Faylın adı: qr_kod.png")
