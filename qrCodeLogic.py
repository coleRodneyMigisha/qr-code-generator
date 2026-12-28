from io import BytesIO

import qrcode
from PIL import ImageColor
from qrcode.exceptions import DataOverflowError

MAX_BYTES = 2331  # the most a QR code holds at medium error correction


def brightness(colour):
    """How bright a colour looks, from 0 (black) to 1 (white)."""
    channels = [c / 255 for c in ImageColor.getrgb(colour)[:3]]
    red, green, blue = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * red + 0.7152 * green + 0.0722 * blue


def easy_to_scan(dark, light):
    return (brightness(light) + 0.05) / (brightness(dark) + 0.05) >= 4


def make_qr(text, dark='#000000', light='#ffffff'):
    """Turn text into a QR code and return it as PNG bytes."""
    if not text.strip():
        raise ValueError('Type something first.')
    try:
        data = text.encode('utf-8')
    except UnicodeEncodeError:
        raise ValueError("That text has a character I can't use.") from None
    if len(data) > MAX_BYTES:
        raise ValueError(f'Too long: a QR code holds about {MAX_BYTES} characters.')
    code = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=4)
    code.add_data(data)
    try:
        code.make(fit=True)
    except (DataOverflowError, ValueError):
        raise ValueError('Too long for a QR code.') from None
    output = BytesIO()
    code.make_image(fill_color=dark, back_color=light).save(output, format='PNG')
    return output.getvalue()
