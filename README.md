Handwritten Digit Classification System

🌟 Project Overview

This project is a complete, standalone desktop application built in Python that uses a Convolutional Neural Network (CNN) to classify handwritten digits (0-9).

What makes this system unique is its integration of a deep learning model with a Pygame-based graphical user interface (GUI) and a simple user authentication system. Users can sign in, draw a digit directly onto the digital canvas, and receive a real-time prediction, or upload an image file for classification.

Key Features

Live Drawing & Prediction: Draw digits using your mouse on the Pygame canvas, and the system predicts the number upon pen-up.

Deep Learning Core: Powered by a pre-trained CNN model built with Keras and TensorFlow.

Image Upload Functionality: Classify digits from external image files (.png, .jpg, etc.) using the O key shortcut.

User Authentication: Includes a basic login and registration system for user management, saving credentials securely (locally in user_data.json).

Interactive Interface: Clear, intuitive UI built using the lightweight and fast Pygame library.

🛠️ Technology Stack

Component

Technology

Role

Model

Keras, TensorFlow

Core deep learning framework for the CNN.

Backend/Logic

Python

Primary programming language for application logic.

GUI

Pygame

Handles the drawing canvas, interactive elements, and display loop.

Image Processing

OpenCV (cv2), NumPy

Used for image resizing, grayscale conversion, padding, and array manipulation.

File Handling

tkinter, json, os

Manages file dialogs (for image upload) and user data persistence.

🚀 Getting Started

Follow these steps to set up and run the project locally.

Prerequisites

You need Python 3.x installed. The application requires a pre-trained model file (bestmodel.h5) to be present in the project directory.

Installation

Clone the repository:

git clone [https://github.com/YourUsername/Handwritten-Digit-Classifier.git](https://github.com/YourUsername/Handwritten-Digit-Classifier.git)
cd Handwritten-Digit-Classifier


Install dependencies:
This project relies on several key libraries, including pygame, tensorflow, keras, and opencv-python.

pip install pygame numpy tensorflow opencv-python
# Note: Keras is generally installed with TensorFlow, but can be added if needed.


Model File:
Ensure you have your trained bestmodel.h5 file in the root directory.

Running the Application

Execute the main Python file:

python app.py


💡 How to Use

The application starts in Login mode.

1. Login/Registration

Register: Press R to switch to the registration screen. Enter a new username and password.

Login: Enter your existing credentials.

Press Enter to switch between the Username and Password fields, and again to submit/log in.

2. Digit Board

Once logged in, you enter the main Digit Board:

Action

Key/Input

Description

Draw Digit

Left Mouse Button

Hold the button and move the mouse to draw on the black canvas.

Predict

Release Mouse Button

The prediction appears instantly next to your drawing.

Clear Canvas

Press N

Clears the drawing board for a new digit.

Upload Image

Press O

Opens a file dialog to classify a digit from an external image file.

Logout

Press ESC

Returns to the Login screen.

💻 Model Architecture (CNN)

The classification task is handled by a deep Convolutional Neural Network (CNN).

Input Layer: Expects 28x28 grayscale images (normalized pixel values).

Architecture: Typically consists of multiple stacks of:

Conv2D layers (e.g., 32 filters, 3x3 kernel).

MaxPooling2D layers.

Dropout for regularization.

Classification Head:

Flatten layer.

Dense layers (e.g., 128 units, ReLU activation).

Final Dense layer with 10 units and Softmax activation for classification across the ten digits (0-9).

🤝 Contribution

This project is maintained by Mrituyanjay Sharma. Feedback and suggestions are welcome!
