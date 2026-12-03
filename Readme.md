# 💸 UPI Payment QR Code Generator

A simple Python script that generates **UPI payment QR codes** for popular payment apps (PhonePe, Paytm and Google Pay) from a single UPI ID. Scan the QR code with any UPI-enabled app to start a payment instantly.

---

## ✨ Features

- Takes your **UPI ID** as input from the terminal
- Builds a standard UPI deep link for each payment app
- Generates a **QR code** for PhonePe, Paytm and Google Pay
- **Saves** each QR code as a PNG image
- **Displays** each QR code immediately after generation

---

## 📁 Project Structure

```
QR Code/
├── takepaymentonline.py   # Main script
└── readme.md              # Project documentation
```

After running the script, these files are created:

```
phonepe_qr.png
paytm_qr.png
google_pay_qr.png
```

---

## 🛠️ Requirements

- Python 3.8 or higher
- [`qrcode`](https://pypi.org/project/qrcode/) library
- [`Pillow`](https://pypi.org/project/pillow/) (needed to save and display images)

---

## 🚀 Installation

1. **Clone or download** this project:

   ```bash
   git clone <your-repo-url>
   cd "QR Code"
   ```

2. **Install the dependencies:**

   ```bash
   pip install qrcode[pil]
   ```

   Or install them separately:

   ```bash
   pip install qrcode pillow
   ```

---

## ▶️ Usage

Run the script:

```bash
python takepaymentonline.py
```

Enter your UPI ID when prompted:

```
Enter Your UPI_ID: yourname@upi
```

The script will generate the QR codes, save them in the project folder, and open each image in your default image viewer.

---

## 🔗 How It Works

The script uses the standard UPI deep link format:

```
upi://pay?pa=UPI_ID&pn=NAME&am=AMOUNT&cu=CURRENCY&tn=MESSAGE
```

| Parameter | Description                      | Required |
| --------- | -------------------------------- | -------- |
| `pa`      | Payee address (your UPI ID)      | ✅ Yes   |
| `pn`      | Payee name                       | ✅ Yes   |
| `am`      | Amount                           | ❌ No    |
| `cu`      | Currency (e.g. `INR`)            | ❌ No    |
| `tn`      | Transaction note / message       | ❌ No    |

**Example link:**

```
upi://pay?pa=yourname@upi&pn=RenuDass
```

Steps performed by the script:

1. Read the UPI ID from the user
2. Build the payment URL for each app
3. Generate a QR code from each URL using `qrcode.make()`
4. Save each QR code as a `.png` file
5. Display each QR code using `.show()`

---

## ⚙️ Customization

**Change the payee name** — edit the `pn` value in the URLs:

```python
phonepe_url = f'upi://pay?pa={upi_id}&pn=YourName'
```

**Add a fixed amount, currency and message:**

```python
phonepe_url = f'upi://pay?pa={upi_id}&pn=YourName&am=100&cu=INR&tn=Payment'
```

---

## 📝 Notes

- The `upi://pay` scheme is universal, so a QR code generated for one app can be scanned by any UPI app.
- On some systems, `.show()` requires an image viewer to be available. If images don't open, check the saved `.png` files directly.
- Make sure your UPI ID is correct before sharing the QR code with anyone.

---

## 🔮 Future Improvements

- [ ] Ask for the payee name, amount and message as input
- [ ] Validate the UPI ID format
- [ ] Add a simple GUI (Tkinter / Streamlit)
- [ ] Generate a single QR code instead of three duplicates

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👤 Author

**SHUBHAM**
