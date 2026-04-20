from PIL import Image, ImageDraw, ImageFont

# Try to load better font (fallback if not available)
try:
    title_font = ImageFont.truetype("arial.ttf", 24)
    label_font = ImageFont.truetype("arial.ttf", 20)
    value_font = ImageFont.truetype("arial.ttf", 20)
except:
    title_font = label_font = value_font = ImageFont.load_default()

def create_sap_screen(company, title, fields, filename):
    width, height = 1200, 700
    img = Image.new("RGB", (width, height), "#f2f2f2")
    draw = ImageDraw.Draw(img)

    # Top blue header
    draw.rectangle([0, 0, width, 70], fill="#0b3c6f")
    
    # Company name (left)
    draw.text((20, 20), company, fill="white", font=title_font)
    
    # Screen title (right)
    draw.text((700, 20), title, fill="white", font=title_font)

    # Draw form box
    draw.rectangle([50, 100, 1150, 650], outline="black", width=2)

    # Fields
    y = 150
    for label, value in fields:
        draw.text((100, y), f"{label}:", fill="black", font=label_font)
        
        # Input box
        draw.rectangle([400, y-5, 1000, y+30], outline="black", width=2)
        draw.text((410, y), value, fill="black", font=value_font)
        
        y += 80

    img.save(filename)
    print(f"{filename} created!")

# Company Name
company_name = "NovaProcure Solutions Pvt. Ltd."

# 1. Purchase Requisition
create_sap_screen(
    company_name,
    "Purchase Requisition - ME51N",
    [
        ("Material", "Laptop"),
        ("Quantity", "10"),
        ("Plant", "1000"),
        ("Delivery Date", "25-04-2026"),
        ("Purchasing Group", "IT01")
    ],
    "PR_ME51N.png"
)

# 2. Purchase Order
create_sap_screen(
    company_name,
    "Purchase Order - ME21N",
    [
        ("Vendor", "ABC Suppliers"),
        ("Material", "Laptop"),
        ("Quantity", "10"),
        ("Price", "₹50,000"),
        ("Delivery Date", "30-04-2026")
    ],
    "PO_ME21N.png"
)

# 3. Goods Receipt
create_sap_screen(
    company_name,
    "Goods Receipt - MIGO",
    [
        ("PO Number", "4500012345"),
        ("Material", "Laptop"),
        ("Received Qty", "10"),
        ("Storage Location", "Warehouse A"),
        ("Status", "Received")
    ],
    "GR_MIGO.png"
)

# 4. Invoice Verification
create_sap_screen(
    company_name,
    "Invoice Verification - MIRO",
    [
        ("Vendor", "ABC Suppliers"),
        ("Invoice Amount", "₹5,00,000"),
        ("PO Reference", "4500012345"),
        ("Status", "Verified"),
        ("Payment Terms", "Net 30 Days")
    ],
    "Invoice_MIRO.png"
)