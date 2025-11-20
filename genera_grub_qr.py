import qrcode

output_dir = "img_output"

# Testo con i comandi GRUB separati da newline
testo_qrcode = "insmod lvm; set root=(hd1,gpt2); linux /vmlinuz root=/dev/mapper/ubuntu--vg-ubuntu--lv ro; initrd /initrd.img"
# Genera il QR Code
qr = qrcode.QRCode(
    version=1,  # Aumenta se il testo è più lungo
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)

qr.add_data(testo_qrcode)
qr.make(fit=True)

# Crea l'immagine
img = qr.make_image(fill_color="black", back_color="white")

# Salva il file
img.save(f"{output_dir}/grub_qrcode.png")
print("QR Code generato: grub_qrcode.png")