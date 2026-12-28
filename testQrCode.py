import unittest
from pathlib import Path
from io import BytesIO

from PIL import Image

from qrCodeLogic import MAX_BYTES, easy_to_scan, make_qr


class TestQrCode(unittest.TestCase):
    def test_makes_a_png_in_the_chosen_colours(self):
        image = Image.open(BytesIO(make_qr('hello', '#112233', '#ffeedd'))).convert('RGB')
        self.assertEqual({colour for _, colour in image.getcolors()}, {(0x11, 0x22, 0x33), (0xff, 0xee, 0xdd)})

    def test_longest_text_fits_and_one_more_does_not(self):
        make_qr('a' * MAX_BYTES)
        for bad in ('a' * (MAX_BYTES + 1), 'é' * MAX_BYTES, '', '  ', '\ud800'):
            with self.assertRaises(ValueError):
                make_qr(bad)

    def test_colour_check(self):
        self.assertTrue(easy_to_scan('#000000', '#ffffff'))
        self.assertFalse(easy_to_scan('#ffffff', '#000000'))
        self.assertFalse(easy_to_scan('#888888', '#999999'))

    def test_only_this_computer_may_open_the_app(self):
        config = Path(__file__).with_name('.streamlit') / 'config.toml'
        self.assertIn('allowedHosts = ["localhost", "127.0.0.1"]', config.read_text(encoding='utf-8'))


if __name__ == '__main__':
    unittest.main()
