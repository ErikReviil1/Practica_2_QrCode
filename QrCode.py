import qrcode
img = qrcode.make('https://www.amazon.com.mx')
img.save("Amazon.png")