import qrcode

#Taking UPI_ID as input from User
upi_id = input("Enter Your UPI_ID: ")
name = input("Enter Your Name: ")

#upi://pay?pa=UPI_ID&pn=NAME&am=AMOUNT&cu=CURRENCY&tn=MESSAGE

#Defining URL for Payment App
payment_url = f'upi://pay?pa={upi_id}&pn={name}'

#Generating QR Code for Payment App
payment_qr = qrcode.make(payment_url)

#Save the QR Code in Image Format(Optional)
payment_qr.save('payment_qr.png')

#Display the QR Code (You may need to install PIL/Pillow)
payment_qr.show()
