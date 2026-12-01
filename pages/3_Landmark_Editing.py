import streamlit as st
import cv2
import numpy as np
from PIL import Image
from streamlit_image_coordinates import streamlit_image_coordinates

st.set_page_config(
    page_title="Landmark Editing",
    layout="wide"
)

st.title("Landmark Editing")

if "landmarks" not in st.session_state:

    st.error(
        "Please detect landmarks first."
    )

    st.stop()

if "processed_image" not in st.session_state:

    st.error(
        "Image not found."
    )

    st.stop()

col1, col2 = st.columns([4, 1])

with col2:

    if st.button("🔄 Reset"):

        keys_to_delete = [
            "image",
            "processed_image",
            "landmarks",
            "annotated_image"
        ]

        for key in keys_to_delete:

            if key in st.session_state:
                del st.session_state[key]

        st.switch_page(
            "1_Upload_Image.py"
        )

st.info(
    """
    **Landmark Editing**

    • Select a landmark (A-H) from the dropdown menu.

    • Click directly on the image to move the selected landmark.

        ◦ You must move to another landmark in the dropdown menu before the change to the previously selected landmark becomes visible.

    • Repeat until all landmarks have been checked.

    • At the end, return to the first landmark you edited using the dropdown menu and verify all landmark placements.

    • Use the reference image below as a guide.
    """
)

st.subheader(
    "Reference Landmark Locations"
)

st.image(
    "AH_location.png",
    caption="Reference Placement for Landmarks A-H",
    width=700
)

st.caption(
    "Use the reference image above as a guide when positioning landmarks."
)

landmark_names = [
    "A", "B", "C", "D",
    "E", "F", "G", "H"
]

selected_landmark = st.selectbox(
    "Select Landmark To Edit",
    landmark_names
)

selected_index = landmark_names.index(
    selected_landmark
)

st.caption(
    f"Currently Editing: {selected_landmark}"
)

colors = [
    (0, 0, 255),
    (0, 255, 0),
    (255, 0, 0),
    (0, 255, 255),
    (255, 0, 255),
    (255, 255, 0),
    (0, 165, 255),
    (128, 0, 128)
]

image = np.array(
    st.session_state.processed_image
).copy()

for i, point in enumerate(
    st.session_state.landmarks
):

    x = int(point[0])
    y = int(point[1])

    color = colors[i]

    radius = 30 if i == selected_index else 20

    cv2.circle(
        image,
        (x, y),
        radius,
        color,
        -1
    )

    cv2.putText(
        image,
        landmark_names[i],
        (x + 35, y - 20),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.2,
        color,
        3
    )

display_image = Image.fromarray(
    cv2.cvtColor(
        image,
        cv2.COLOR_BGR2RGB
    )
)

clicked = streamlit_image_coordinates(
    display_image,
    key=f"landmark_click_{selected_landmark}"
)

if clicked is not None:

    if (
        f"last_click_{selected_landmark}"
        not in st.session_state
        or
        st.session_state[
            f"last_click_{selected_landmark}"
        ] != (
            clicked["x"],
            clicked["y"]
        )
    ):

        st.session_state[
            f"last_click_{selected_landmark}"
        ] = (
            clicked["x"],
            clicked["y"]
        )

        st.session_state.landmarks[
            selected_index
        ] = [
            clicked["x"],
            clicked["y"]
        ]

if st.button(
    "Continue To Distance Measurements"
):

    st.switch_page(
        "pages/4_Distance_Measurements.py"
    )
