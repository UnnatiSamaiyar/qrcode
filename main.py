import qrcode

# Universal maps URL — opens in Google Maps on Android, Apple Maps on iPhone
maps_url = "https://maps.google.com/?q=28.50131,77.530079"

# Generate the QR code
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)
qr.add_data(maps_url)
qr.make(fit=True)

# Save the image
img = qr.make_image(fill_color="black", back_color="white")
img.save("universal_map_qr.png")

print("✅ Universal QR code generated: universal_map_qr.png")
print("📍 Scanning it will open:")
print("   • Google Maps app on Android")
print("   • Apple Maps app on iPhone")
print("   • Google Maps site on desktop browsers")
