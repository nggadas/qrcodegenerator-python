"""Sample script"""

import qrcode

from qrcode.constants import ERROR_CORRECT_H

qr = qrcode.QRCode(
    version=2,
    error_correction=ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

qr.add_data("Merry Christmas!")
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("hello_qr.png")
