import streamlit as st
import cv2
import numpy as np

from convert_grayscale import convert_to_grayscale

st.set_page_config(page_title="Grayscale Converter", page_icon="📷")

st.title("Grayscale Image Converter")
st.write("Upload a color image to see the original next to its grayscale version (OpenCV).")

uploaded_file = st.file_uploader(
    "Choose an image…",
    type=["jpg", "jpeg", "png", "webp"],
    help="Supported: JPG, JPEG, PNG, WebP",
)

if uploaded_file is not None:
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    img_bgr = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    if img_bgr is None:
        st.error("Could not read that file as an image. Try another file.")
    else:
        img_gray = convert_to_grayscale(img_bgr)
        img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

        col1, col2 = st.columns(2, gap="medium")

        with col1:
            st.subheader("Original")
            st.image(img_rgb, use_container_width=True)

        with col2:
            st.subheader("Grayscale")
            st.image(img_gray, use_container_width=True)

        st.markdown("---")
        st.subheader("Download grayscale")
        fmt = st.radio("Save as", ["JPEG", "PNG"], horizontal=True)
        ext = ".jpg" if fmt == "JPEG" else ".png"
        mime = "image/jpeg" if fmt == "JPEG" else "image/png"
        encode_flag = [int(cv2.IMWRITE_JPEG_QUALITY), 95] if fmt == "JPEG" else [int(cv2.IMWRITE_PNG_COMPRESSION), 3]

        ok, buffer = cv2.imencode(ext, img_gray, encode_flag)
        if ok:
            st.download_button(
                label=f"Download grayscale ({fmt})",
                data=buffer.tobytes(),
                file_name=f"grayscale{ext}",
                mime=mime,
                type="primary",
                use_container_width=True,
            )
        else:
            st.error("Could not encode the grayscale image for download.")
