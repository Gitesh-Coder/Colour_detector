import cv2
import numpy as np
import streamlit as st
from PIL import Image
from streamlit_image_coordinates import streamlit_image_coordinates

st.set_page_config(page_title="Color Detector", page_icon="🎨")

# (name, BGR colour) - OpenCV uses BGR order
COLORS = [
    ("RED", (0, 0, 255)),
    ("GREEN", (0, 255, 0)),
    ("BLUE", (255, 0, 0)),
    ("YELLOW", (0, 255, 255)),
    ("WHITE", (255, 255, 255)),
    ("BLACK", (0, 0, 0)),
]


@st.cache_data
def build_image():
    img = np.zeros((400, 600, 3), dtype=np.uint8)
    for i, (name, color) in enumerate(COLORS):
        x = (i % 3) * 200
        y = (i // 3) * 200
        cv2.rectangle(img, (x, y), (x + 199, y + 199), color, -1)
        cv2.putText(
            img, name, (x + 20, y + 100),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8,
            (128, 128, 128) if name == "WHITE" else (255, 255, 255), 2,
        )
    return img


def classify(r, g, b):
    if r > 200 and g < 100 and b < 100:
        return "RED"
    elif g > 200 and r < 100 and b < 100:
        return "GREEN"
    elif b > 200 and r < 100 and g < 100:
        return "BLUE"
    elif r > 200 and g > 200 and b < 100:
        return "YELLOW"
    elif r > 200 and g > 200 and b > 200:
        return "WHITE"
    return "BLACK"


img = build_image()

st.title("🎨 Color Detector")
st.write("Click on any block in the image to detect its colour.")

# OpenCV images are BGR, so convert to RGB for display in the browser
click = streamlit_image_coordinates(
    Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)), key="color_image"
)

if click:
    # the browser may scale the image, so map the click back to original pixels
    x = min(int(click["x"] * img.shape[1] / click["width"]), img.shape[1] - 1)
    y = min(int(click["y"] * img.shape[0] / click["height"]), img.shape[0] - 1)
    b, g, r = (int(v) for v in img[y, x])

    c1, c2, c3 = st.columns(3)
    c1.metric("Red", r)
    c2.metric("Green", g)
    c3.metric("Blue", b)
    st.success(f"Color: {classify(r, g, b)}")
