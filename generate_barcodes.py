from barcode import Code128, Code39
import barcode
from barcode.writer import ImageWriter

# "insmod lvm",
# "set root=(hd1,gpt2)",
# "linux /vmlinuz root=/dev/mapper/ubuntu--vg-ubuntu--lv ro",
# "initrd /initrd.img",
# "boot"

output_dir = "img_output"

no_terminator = "0B20201"

comandi_no_terminator = [
    # "insmod lvm",
    # "set root=",
    "(hd0,gpt2)",
    # "linux ",
    # "/vmlinuz ",
    # "root=/dev/",
    # "mapper/ubu",
    # "ntu--vg-ub",
    # "untu--lv ro",
    # "initrd ",
    # "/initrd.img",
    # "boot"
]

comandi = [
    "insmod lvm",
    "set root=\\",
    "(hd1,gpt2)",
    "linux \\",
    "/vmlinuz \\",
    "root=/dev/\\",
    "mapper/ubu\\",
    "ntu--vg-ub\\",
    "untu--lv ro",
    "initrd \\",
    "/initrd.img",
    "boot"
]
comandi2 = [
    'set v="root=/dev/mapper/ubuntu--vg-ubuntu--lv ro"',
    "linux /vmlinuz $v"
    ]
comandi3 = [
    'set d="/dev/mapper/ubuntu--vg-ubuntu--lv"',
    "linux /vmlinuz root=$d ro"
]

comandi4 = [
    'set u="ubuntu--vg-ubuntu--lv"',
    'set d="/dev/mapper/$u"',
    "linux /vmlinuz root=$d ro",
]

comandi4 = [
    'set a="ubuntu--"',
    'set m="mapper"',
    'set u="$avg-$alv"',
    'set d="/dev/$m/$u"',
    "linux /vmlinuz root=$d",
]

comandi5 = [
    "linux /vmlinuz\\",
    "root=/dev/mappe\\",
    "r/ubuntu--vg-ub\\",
    "untu--lv ro"
]

# for i, cmd in enumerate(comandi3):
#     ean = Code128(cmd)
#     ean.save(f'comando2_{i+1}')

options = {
    'module_width': 0.5,      # larghezza modulo in mm
    'module_height': 15,      # altezza barre in mm
    'font_size': 10,          # dimensione testo sotto
    'text_distance': 5,       # distanza tra barcode e testo
    'dpi': 300,               # risoluzione (importante!)
}


barcode_obj = Code128(no_terminator, writer=ImageWriter())
barcode_obj.save(f'netum_no_terminator.png')
print(f"✓ Creato: netum_no_terminator.png")

for i, cmd in enumerate(comandi, 1):
    barcode_obj = Code128(cmd, writer=ImageWriter())
    barcode_obj.save(f'{output_dir}/grub_cmd_01_{i:02d}')
    print(f"✓ Creato: grub_cmd_01_{i:02d}.png")