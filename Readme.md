# 💸 UPI QR Code Generator

A simple Python script that generates a **UPI payment QR code** from your UPI ID. Scan it with any UPI-enabled app (PhonePe, Google Pay, Paytm, BHIM, etc.) to start a payment instantly.

---

## ✨ Features

- Takes your **UPI ID** as input from the terminal
- Builds a standard UPI payment link
- Generates a **QR code** that works with any UPI app
- **Saves** the QR code as a PNG image
- **Displays** the QR code right after generation

---

## 📁 Project Structure

```
UPI QR Code Generator/
├── takepaymentonline.py   # Main script
├── payment_qr.png         # Generated QR code (created after running)
└── readme.md              # Project documentation
```

---

## 🛠️ Requirements

- Python 3.8 or higher
- [`qrcode`](https://pypi.org/project/qrcode/) library
- [`Pillow`](https://pypi.org/project/pillow/) (needed to save and display the image)

---

## 🚀 Installation

1. **Clone or download** this project:

   ```bash
   git clone <your-repo-url>
   cd "UPI QR Code Generator"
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

The QR code is saved as `payment_qr.png` in the project folder and opens automatically in your default image viewer.

---

## 🔗 How It Works

The script uses the standard UPI deep link format:

```
upi://pay?pa=UPI_ID&pn=NAME&am=AMOUNT&cu=CURRENCY&tn=MESSAGE
```

| Parameter | Description                 | Required |
| --------- | --------------------------- | -------- |
| `pa`      | Payee address (your UPI ID) | ✅ Yes   |
| `pn`      | Payee name                  | ✅ Yes   |
| `am`      | Amount                      | ❌ No    |
| `cu`      | Currency (e.g. `INR`)       | ❌ No    |
| `tn`      | Transaction note / message  | ❌ No    |

**Example link:**

```
upi://pay?pa=yourname@upi&pn=SHUBHAM
```

Steps performed by the script:

1. Read the UPI ID from the user
2. Build the payment URL
3. Generate the QR code with `qrcode.make()`
4. Save it as `payment_qr.png`
5. Display it using `.show()`

---

## ⚙️ Customization

**Change the payee name** by editing the `pn` value:

```python
payment_url = f'upi://pay?pa={upi_id}&pn=YourName'
```

**Add a fixed amount, currency and message:**

```python
payment_url = f'upi://pay?pa={upi_id}&pn=YourName&am=100&cu=INR&tn=Payment'
```

---

## 📝 Notes

- The `upi://pay` scheme is universal, so the same QR code works in all UPI apps.
- If `.show()` doesn't open the image, open `payment_qr.png` directly from the project folder.
- Double-check your UPI ID before sharing the QR code with anyone.

---

## 🔮 Future Improvements

- [ ] Ask for the payee name, amount and message as input
- [ ] Validate the UPI ID format
- [ ] Add a simple GUI (Tkinter / Streamlit)
- [ ] Add error handling for empty or invalid input

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👤 Author

**Shubham**
