from datetime import datetime
import os
import json
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

# ------------- CONFIG ------------ 
"""
Brand details
"""
COMPANY_NAME = "SHALOM SHOES"
COMPANY_LOCATION = "Aba, Abia State"
COMPANY_EMAIL = "shalomshoes183@gmail.com"
COMPANY_PHONE = "+2349060916930"
LOGO_PATH = "FullLogo.jpg"
DATA_FILE = "invoices.json"


# ----------- FUNCTIONS ---------------
def get_customer_details():
    """
    Collects customer and invoice-related information.
    Keeping this in a function to make the code cleaner
    and easier to maintain incase I need to expand later.
    """
    
    return {
        "name": input("Customer name: "),
        "phone": input("Phone number: "),
        "email": input("Email: "),
        "location": input("Location: "),
        "invoice_number": input("Invoice Number (e.g INV-001): "),
        "date": datetime.now().strftime("%d-%m-%Y %H:%M")
    }


def get_items():
    """
    Collects all purchased items for the invoice and
    multiple entries until the user decides to stop.
    """

    items = []
    grand_total = 0

    while True:
        try:
            name = input("Product name: ")
            model = input("Model: ")
            qty = int(input("Quantity(in pairs): "))
            price = float(input("Price(in₦): "))

            subtotal = qty * price
            grand_total += subtotal

            items.append({
                "name": name,
                "model": model,
                "qty": qty,
                "price": price,
                "subtotal": subtotal
            })

            if input("Add another item? (yes/no): ").lower() != "yes":
                break

        except ValueError:
            print("❌Invalid input. Quantity and price must be numbers.")

    return items, grand_total


#save invoice
def save_invoice(customer, items):
    invoice_data = []

    if os.path.exists(DATA_FILE) and os.path.getsize(DATA_FILE) > 0:
        with open(DATA_FILE, "r") as f:
            invoice_data = json.load(f)

    for item in items:
        invoice_data.append({
            "customer": customer["name"],
            "location": customer["location"],
            "phone": customer["phone"],
            "model": item["model"],
            "qty": item["qty"],
            "price": item["price"],
            "subtotal": item["subtotal"],
            "date": customer["date"]
        })

    with open(DATA_FILE, "w") as f:
        json.dump(invoice_data, f, indent=4)

#writing and generating invoice pdf
def generate_pdf(customer, items, total):
    c = canvas.Canvas(f"{customer['invoice_number']}.pdf", pagesize=A4)
    width, height = A4
    y = height - 50

    if os.path.exists(LOGO_PATH):
        c.drawImage(LOGO_PATH, 40, height - 100, width=120, height=60, mask="auto")

    c.setFont("Helvetica-Bold", 20)
    c.drawString(200, y, COMPANY_NAME)
    y -= 30

    c.setFont("Helvetica", 12)
    c.drawString(50, y, f"Invoice No: {customer['invoice_number']}")
    y -= 15
    c.drawString(50, y, f"Date: {customer['date']}")
    y -= 25

    for item in items:
        c.drawString(50, y, f"{item['model']} x {item['qty']}")
        c.drawString(300, y, f"₦{item['subtotal']:,.2f}")
        y -= 20

    y -= 10
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y, f"Total: ₦{total:,.2f}")

    y -= 40
    c.setFont("Helvetica-Oblique", 12)
    c.drawString(50, y, "Thank you for your patronage!")

    c.save()


# ----------- MAIN ---------------
def main():
    print("📄 AUTOMATED INVOICE GENERATOR\n")

    customer = get_customer_details()
    items, total = get_items()

    save_invoice(customer, items)
    generate_pdf(customer, items, total)

    print("\n✅Invoice generated and saved successfully!")


if __name__ == "__main__":
    main()