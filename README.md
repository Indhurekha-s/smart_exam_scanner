Smart Exam Answer Scanner
Overview

Smart Exam Answer Scanner is an automated Optical Mark Recognition (OMR) system developed using Python, OpenCV, and Streamlit. The application scans OMR answer sheet images, detects marked answers, and generates question-wise outputs automatically.

The project is designed to reduce manual correction time and improve evaluation accuracy in examinations.

Features
Upload OMR answer sheet images
Automatic bubble detection
Answer recognition using image processing
Question-wise answer generation
Real-time processing using Streamlit
Preprocessing techniques for noise reduction
Supports scanned and photographed OMR sheets
Technologies Used
Python
OpenCV
NumPy
Streamlit
Pillow (PIL)
Project Workflow
1. Image Upload

The user uploads an OMR sheet image through the Streamlit web interface.

2. Image Preprocessing

The uploaded image undergoes:

Grayscale conversion
Gaussian blur
Adaptive thresholding

These steps improve bubble visibility and reduce noise.

3. Bubble Detection

OpenCV contour detection is used to identify answer bubbles from the OMR sheet.

4. Answer Prediction

The system calculates pixel intensity inside each bubble region and identifies the darkest bubble as the selected answer.

5. Output Generation

Detected answers are displayed question-wise in the application interface.

Installation

Install the required packages:

pip install streamlit opencv-python numpy pillow
Running the Application

Save the project file as:

examapp.py

Run the Streamlit application:

streamlit run examapp.py
Project Structure
Smart-Exam-Answer-Scanner/
│
├── examapp.py
├── README.md
├── requirements.txt
└── sample_omr_images/
Sample Output
Q1 : A
Q2 : C
Q3 : B
Q4 : D
Applications
Schools
Colleges
Competitive examinations
Training institutes
Online assessments
Limitations
Works best with fixed OMR templates
Detection accuracy depends on image quality
Tilted or heavily noisy images may affect prediction accuracy
Future Improvements
CNN-based answer classification
Perspective correction
Support for multiple OMR templates
Deep learning-based bubble detection
Result export to CSV or PDF
Conclusion

Smart Exam Answer Scanner automates the process of OMR answer evaluation using computer vision techniques. The project demonstrates how image processing can be applied to educational assessment systems for faster and more efficient evaluation.
