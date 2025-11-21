import qrcode

form_url = "http://127.0.0.1:8000/enquiry/"

img = qrcode.make(form_url)
img.save("enquiry_qr.png")

print("QR generated!")
