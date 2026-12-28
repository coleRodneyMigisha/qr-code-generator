import streamlit as st

from qrCodeLogic import easy_to_scan, make_qr

st.set_page_config(page_title='qr code generator', page_icon='qr_code_logo.png', layout='centered')
st.html("""<style>
[data-testid='stMainBlockContainer'] { padding: 3rem 1rem 2rem; }
[data-testid='stHorizontalBlock'] { flex-wrap: nowrap; }
[data-testid='stColumn'] { min-width: 0; }
</style>""")
st.title(':violet[QR] code generator')
st.caption('text in, squares out')

text = st.text_area('Text or link', placeholder='https://github.com/coleRodneyMigisha')
left, right = st.columns(2)
dark = left.color_picker('Squares', '#000000')
light = right.color_picker('Background', '#ffffff')

if not text.strip():
    st.stop()
if not easy_to_scan(dark, light):
    st.warning('Phones may not read these colours. Use dark squares on a light background.')

try:
    image = make_qr(text, dark, light)
except ValueError as error:
    st.error(str(error))
    st.stop()

st.image(image, width=320)
st.download_button('Download PNG', image, 'qr_code.png', 'image/png', type='primary', width='stretch')
