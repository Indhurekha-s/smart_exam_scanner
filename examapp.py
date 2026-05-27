import streamlit as st
import cv2
import numpy as np
from PIL import Image

st.title("📝 Smart Exam Answer Scanner")

uploaded_file = st.file_uploader(
    "Upload OMR Sheet",
    type=["jpg", "png", "jpeg"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    img = np.array(image)

    st.image(img, caption="Uploaded OMR")

    # Resize fixed size
    img = cv2.resize(img, (900, 700))

    # Convert grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Blur image
    gray = cv2.GaussianBlur(gray, (7,7), 0)

# Better threshold
    thresh = cv2.adaptiveThreshold(
    gray,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY_INV,
    11,
    2
)

    # OMR settings
    questions = 30
    choices = 4

    answers = {}

    # Grid positions
    start_x = 120
    start_y = 60

    row_gap = 45
    col_gap = 42

    bubble_size = 25

    options = ["A", "B", "C", "D"]

    question_no = 1

    for row in range(10):

        for section in range(3):

            y = start_y + row * row_gap

            x_base = start_x + section * 290

            bubble_values = []

            for col in range(4):

                x = x_base + col * col_gap

                roi = thresh[
                    y:y + bubble_size,
                    x:x + bubble_size
                ]

                total = cv2.countNonZero(roi)

                bubble_values.append(total)

                cv2.rectangle(
                    img,
                    (x, y),
                    (x + bubble_size, y + bubble_size),
                    (0, 255, 0),
                    2
                )

            marked = np.argmax(bubble_values)

            answers[f"Q{question_no}"] = options[marked]

            question_no += 1

    st.image(img, caption="Detected Bubbles")

    st.subheader("Detected Answers")

    st.write(answers)