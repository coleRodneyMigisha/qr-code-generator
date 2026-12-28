# qr-code-generator
Type something, get a QR code. That's it, that's the project.

You can pick your own colours, and it warns you if a phone might struggle to read them
Then download it as a PNG and stick it wherever you like

Special recognition to the qrcode library for the hard maths

To run it, open a terminal in this folder and type:

```
pip install -r requirements.txt
streamlit run qrCodeUI.py
```
and it will open up in a browser

The logic is in qrCodeLogic.py if you want to see how it works. To run the tests: `python -m unittest testQrCode.py`

Feel free to try it out
Thank You!
