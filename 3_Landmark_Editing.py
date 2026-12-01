import streamlit as st
import cv2
import numpy as np
from PIL import Image
from streamlit_drawable_canvas import st_canvas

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
            "app.py"
        )

st.info(
    """
    **Landmark Editing**

    • Select a landmark (A-H) from the dropdown menu.

    • Click once where that landmark should be placed.

    • Select a different landmark to confirm and save the previous location.

    • Repeat until all landmarks have been checked.

    • Return to the first landmark you edited and verify all placements.

    **Note:** If a landmark appears to move unexpectedly after clicking,
    do not click again. Select another landmark first to save the placement.

    **Note:** Ignore the toolbar that appears after clicking on the image.
    Do not use the undo, redo, draw, or delete buttons.
    """
)

st.subheader(
    "Reference Landmark Locations"
)

st.image(
    "AH_location.png",
    caption="Reference Placement for Landmarks A–H",
    width=700
)

st.caption(
    "Use the reference image above as a guide when positioning landmarks."
)

zoom = st.slider(
    "Zoom Level (%)",
    min_value=100,
    max_value=300,
    value=150,
    step=25
)

canvas_size = int(
    800 * (zoom / 100)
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
    (0, 0, 255),      # A
    (0, 255, 0),      # B
    (255, 0, 0),      # C
    (0, 255, 255),    # D
    (255, 0, 255),    # E
    (255, 255, 0),    # F
    (0, 165, 255),    # G
    (128, 0, 128)     # H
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

    if i == selected_index:

        cv2.circle(
            image,
            (x, y),
            45,
            (255, 255, 255),
            6
        )

        cv2.circle(
            image,
            (x, y),
            30,
            color,
            -1
        )

    else:

        cv2.circle(
            image,
            (x, y),
            25,
            color,
            -1
        )

    cv2.putText(
        image,
        landmark_names[i],
        (x + 45, y - 35),
        cv2.FONT_HERSHEY_SIMPLEX,
        2,
        color,
        6
    )

canvas_background = Image.fromarray(
    image
)

canvas_result = st_canvas(
    fill_color="rgba(255,255,255,0.1)",
    stroke_width=1,
    stroke_color="white",
    background_image=canvas_background,
    update_streamlit=True,
    height=canvas_size,
    width=canvas_size,
    drawing_mode="point",
    key="canvas"
)

if canvas_result.json_data is not None:

    objects = canvas_result.json_data.get(
        "objects",
        []
    )

    if len(objects) > 0:

        latest_point = objects[-1]

        x_canvas = latest_point["left"]
        y_canvas = latest_point["top"]

        image_width = (
            st.session_state.processed_image.width
        )

        image_height = (
            st.session_state.processed_image.height
        )

        x_actual = (
            x_canvas / canvas_size
        ) * image_width

        y_actual = (
            y_canvas / canvas_size
        ) * image_height

        st.session_state.landmarks[
            selected_index
        ] = [
            x_actual,
            y_actual
        ]

st.caption(
    "When all landmark positions have been verified, continue to Distance Measurements."
)

if st.button(
    "Continue To Distance Measurements"
):

    st.switch_page(
        "pages/4_Distance_Measurements.py"
    )