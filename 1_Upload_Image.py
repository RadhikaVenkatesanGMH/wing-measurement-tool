import streamlit as st
from PIL import Image

TRAIN_WIDTH = 2880
TRAIN_HEIGHT = 2160

st.set_page_config(
    page_title="Wing Measurement Tool",
    layout="wide"
)

st.title("🦋 Wing Measurement Tool")

if st.button("🔄 Reset Page"):

    keys_to_delete = [
        "image",
        "processed_image",
        "landmarks",
        "annotated_image"
    ]

    for key in keys_to_delete:

        if key in st.session_state:
            del st.session_state[key]

    st.rerun()

st.info(
    """
    **Image Preparation**

    • Upload a wing image.

    • Compare the uploaded image to the reference image below.

        ◦ Flip and rotate the wing until it matches the reference orientation.

        ◦ The broader portion of the wing should be positioned on the right.

        ◦ The wing midline should appear horizontal.

    • Continue once the image has been properly oriented.
    """
)

uploaded_file = st.file_uploader(
    "Upload Wing Image",
    type=[
        "png",
        "jpg",
        "jpeg",
        "tif",
        "tiff"
    ]
)

if uploaded_file is not None:

    image = Image.open(
    uploaded_file
    ).convert("RGB")

    if "image" not in st.session_state:

        st.session_state.image = image

    width, height = image.size

    st.caption(
        f"Uploaded Resolution: {width} × {height}"
    )

    needs_resize = (
        width != TRAIN_WIDTH
        or
        height != TRAIN_HEIGHT
    )

    resize_to_training = False

    if needs_resize:

        st.warning(
            f"Model training resolution: {TRAIN_WIDTH} × {TRAIN_HEIGHT}"
        )

        resize_to_training = st.checkbox(
            f"Resize image to {TRAIN_WIDTH} × {TRAIN_HEIGHT}"
        )

    st.subheader(
        "Reference Wing Orientation"
    )

    st.image(
        "reference_wing.png",
        caption="Correct Wing Orientation",
        width=500
    )

    st.subheader(
        "Image Preparation"
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "↔ Flip Horizontal"
        ):

            st.session_state.image = (
                st.session_state.image.transpose(
                    Image.FLIP_LEFT_RIGHT
                )
            )

    with col2:

        if st.button(
            "↕ Flip Vertical"
        ):

            st.session_state.image = (
                st.session_state.image.transpose(
                    Image.FLIP_TOP_BOTTOM
                )
            )

    rotation_angle = st.slider(
        "Rotation Angle",
        min_value=-180,
        max_value=180,
        value=0,
        step=1
    )

    preview_image = (
        st.session_state.image.rotate(
            rotation_angle,
            expand=True
        )
    )

    st.subheader(
        "Preview"
    )

    st.image(
        preview_image,
        use_container_width=True
    )

    can_continue = (
        not needs_resize
        or
        resize_to_training
    )

    if not can_continue:

        st.error(
            "Please resize the image before continuing."
        )

    if st.button(
        "Continue To Landmark Detection",
        disabled=not can_continue
    ):

        if resize_to_training:

            st.session_state.processed_image = (
                preview_image.resize(
                    (
                        TRAIN_WIDTH,
                        TRAIN_HEIGHT
                    )
                )
            )

        else:

            st.session_state.processed_image = (
                preview_image
            )

        st.switch_page(
            "pages/2_Landmark_Detection.py"
        )
