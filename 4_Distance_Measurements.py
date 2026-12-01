import streamlit as st
import math

st.set_page_config(
    page_title="Distance Measurements",
    layout="wide"
)

st.title("Distance Measurements")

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

if "landmarks" not in st.session_state:

    st.error(
        "Please detect landmarks first."
    )

    st.stop()

PIXEL_TO_MICRON = 250 / 243

st.info(
    """
    **Distance Measurements**

    • Measurements are calculated using the finalized landmark positions.

    • All values are reported in micrometers (µm).

    • Record the measurements as needed.

    • If any landmark position is incorrect,
      return to the Landmark Editing page and update the landmark before resetting.
    """
)

points = st.session_state.landmarks

A = points[0]
B = points[1]
C = points[2]
D = points[3]
E = points[4]
F = points[5]
G = points[6]
H = points[7]

def calc_dist(p1, p2):

    dx = p2[0] - p1[0]
    dy = p2[1] - p1[1]

    dist_pixels = math.sqrt(
        dx**2 + dy**2
    )

    return dist_pixels * PIXEL_TO_MICRON

AB = calc_dist(A, B)
BC = calc_dist(B, C)
CD = calc_dist(C, D)
EF = calc_dist(E, F)
GH = calc_dist(G, H)
AD = calc_dist(A, D)
BH = calc_dist(B, H)

st.subheader(
    "Wing Measurements (µm)"
)

col1, col2 = st.columns(2)

with col1:

    st.markdown("## AB")
    st.markdown(f"#### {AB:.2f} µm")

    st.markdown("## BC")
    st.markdown(f"#### {BC:.2f} µm")

    st.markdown("## CD")
    st.markdown(f"#### {CD:.2f} µm")

    st.markdown("## EF")
    st.markdown(f"#### {EF:.2f} µm")

with col2:

    st.markdown("## GH")
    st.markdown(f"#### {GH:.2f} µm")

    st.markdown("## AD")
    st.markdown(f"#### {AD:.2f} µm")

    st.markdown("## BH")
    st.markdown(f"#### {BH:.2f} µm")

st.caption(
    "Measurements calculated successfully."
)