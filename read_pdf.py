from pypdf import PdfReader

# Read the PDF
reader = PdfReader("sample.pdf")
page = reader.pages[0]
text = page.extract_text().lower() # .lower() makes it case-insensitive

print("--- Reviewing Document ---")

# List of required fields for a basic BMR
required_fields = ["batch", "date", "signature"]
anomalies = []

# Check each field
for field in required_fields:
    if field in text:
        print(f"✅ {field.capitalize()} found.")
    else:
        print(f"❌ Anomaly: {field.capitalize()} is MISSING.")
        anomalies.append(field)

print("-------------------------")

# Summary
if len(anomalies) > 0:
    print(f"Action Required: {len(anomalies)} anomalies found.")
else:
    print("Document looks complete.")