import streamlit as st
import numpy as np
from ultralytics import YOLO

st.set_page_config(
    page_title="Landmark Detection",
    layout="wide"
)

st.title("Landmark Detection")

if "processed_image" not in st.session_state:

    st.error(
        "Please complete Image Preparation first."
    )

    st.stop()

st.info(
    """
    **Landmark Detection**

    • Review the prepared wing image below.

    • Click **Detect Landmarks** to automatically identify landmarks A-H.

    • Review the resulting landmark image.

    • If any landmark positions need adjustment, continue to the Landmark Editing page.
    """
)

st.image(
    st.session_state.processed_image,
    caption="Prepared Wing Image",
    use_container_width=True
)

if st.button(
    "Detect Landmarks"
):

    try:

        model = YOLO(
            "models/best.pt"
        )

        image_np = np.array(
            st.session_state.processed_image
        )

        results = model.predict(
            source=image_np,
            conf=0.01,
            verbose=False
        )

        result = results[0]

        if len(result.boxes) == 0:

            st.error(
                "No wing was detected."
            )

        else:

            annotated_image = result.plot()

            st.session_state.landmarks = (
                result.keypoints.xy[0]
                .cpu()
                .numpy()
            )

            st.session_state.annotated_image = (
                annotated_image
            )

    except Exception as e:

        st.error(
            str(e)
        )

if "annotated_image" in st.session_state:

    st.image(
        st.session_state.annotated_image,
        caption="Detected Landmarks",
        use_container_width=True
    )

    st.success(
        "Landmarks detected successfully."
    )

    if st.button(
        "Continue To Landmark Editing"
    ):

        st.switch_page(
            "pages/3_Landmark_Editing.py"
        )