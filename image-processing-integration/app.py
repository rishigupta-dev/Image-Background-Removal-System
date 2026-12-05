"""Streamlit app connecting the image upload screen to background removal."""

import hashlib
import tempfile
from pathlib import Path

import streamlit as st

from upload_ui import render_upload
from Background_removal.background_removal import remove_background


st.set_page_config(page_title="Image Background Removal", page_icon="🖼️")
st.title("Image Background Removal")
st.write("Upload an image, remove its background, and download the transparent PNG.")

uploaded_file = render_upload()

# A changed upload clears the previous output so an old result is never shown
# for a newly selected image.
if uploaded_file is None:
    st.session_state.pop("current_upload_fingerprint", None)
    st.session_state.pop("processed_image_bytes", None)
    st.session_state.pop("processed_image_name", None)
else:
    uploaded_bytes = uploaded_file.getvalue()
    upload_fingerprint = hashlib.sha256(uploaded_bytes).hexdigest()

    if st.session_state.get("current_upload_fingerprint") != upload_fingerprint:
        st.session_state["current_upload_fingerprint"] = upload_fingerprint
        st.session_state.pop("processed_image_bytes", None)
        st.session_state.pop("processed_image_name", None)

    if st.button("Remove Background", type="primary"):
        input_suffix = Path(uploaded_file.name).suffix.lower()
        # The upload screen accepts JPG/JPEG/PNG. Keep the original extension
        # because the existing processing function validates the file suffix.
        if input_suffix not in {".jpg", ".jpeg", ".png"}:
            st.error("Please upload a JPG or PNG image.")
        else:
            try:
                with tempfile.TemporaryDirectory() as temporary_folder:
                    temporary_path = Path(temporary_folder)
                    input_path = temporary_path / f"uploaded_image{input_suffix}"
                    output_path = temporary_path / "background_removed.png"

                    input_path.write_bytes(uploaded_bytes)
                    remove_background(input_path, output_path)

                    # Read the PNG before TemporaryDirectory removes its files.
                    result_bytes = output_path.read_bytes()

                st.session_state["processed_image_bytes"] = result_bytes
                original_stem = Path(uploaded_file.name).stem or "image"
                st.session_state["processed_image_name"] = (
                    f"{original_stem}_background_removed.png"
                )
                st.success("Background removed successfully.")
            except Exception as error:
                st.session_state.pop("processed_image_bytes", None)
                st.session_state.pop("processed_image_name", None)
                st.error(
                    "Background removal could not be completed. "
                    f"Please check the image and installed dependencies. Details: {error}"
                )

    result_bytes = st.session_state.get("processed_image_bytes")
    if result_bytes:
        st.subheader("Background-removed image")
        st.image(result_bytes, caption="Transparent PNG", use_container_width=True)
        st.download_button(
            label="Download PNG",
            data=result_bytes,
            file_name=st.session_state.get(
                "processed_image_name", "background_removed.png"
            ),
            mime="image/png",
        )
