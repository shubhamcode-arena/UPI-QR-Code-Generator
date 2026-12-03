import qrcode

#Taking UPI_ID as input from User
upi_id = input("Enter Your UPI_ID: ")

#upi://pay?pa=UPI_ID&pn=NAME&am=AMOUNT&cu=CURRENCY&tn=MESSAGE


#Defining URL for every Payment App
phonepe_url = f'upi://pay?pa={upi_id}&pn=SHUBHAM'
paytm_url = f'upi://pay?pa={upi_id}&pn=SHUBHAM'
google_pay_url = f'upi://pay?pa={upi_id}&pn=SHUBHAM'

#Generating QR Code for every Payment App
phonepe_qr = qrcode.make(phonepe_url)
paytm_qr = qrcode.make(paytm_url)
google_pay_qr = qrcode.make(paytm_url)

#Save the QR Code in Image Format(Optional)
phonepe_qr.save('phonepe_qr.png')
paytm_qr.save('paytm_qr.png')
google_pay_qr.save('google_pay_qr.png')

#Display the QR Code (You may need to install PIL/Pillow)
phonepe_qr.show()
paytm_qr.show()
google_pay_qr.show()
