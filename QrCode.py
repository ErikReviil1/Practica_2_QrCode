import qrcode
img = qrcode.make('https://classroom.google.com/')
img.save("Classroom.png")