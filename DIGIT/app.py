import pygame
import sys
from pygame.locals import *
import numpy as np
from keras.models import load_model  # type: ignore
import cv2
from tkinter import Tk
from tkinter.filedialog import askopenfilename
import json
import os

# Constants
WINDOWSIZEX = 640
WINDOWSIZEY = 480
BOUNDARYINC = 5
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
IMAGESAVE = False
USER_DATA_FILE = "user_data.json"

# Load pre-trained model
MODEL = load_model("bestmodel.h5")
LABELS = {0: "Zero", 1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven", 8: "Eight", 9: "Nine"}

# Initialize pygame
pygame.init()
FONT = pygame.font.Font(None, 36)  # Default font
DISPLAYSURF = pygame.display.set_mode((WINDOWSIZEX, WINDOWSIZEY))
pygame.display.set_caption("Digit Board")

# Initialize Tkinter for file dialogs
root = Tk()
root.withdraw()  # Hide the main Tkinter window

# Variables
iswriting = False
number_xcord = []
number_ycord = []
image_cnt = 1
PREDICT = True
username = ""
password = ""
input_active = "username"
login_screen = True
register_screen = False
upload_image = False
uploaded_image_path = ""
mode = "login"  # Can be "login" or "register"
welcome_message = "" 

# Function to render text on the screen
def render_text(text, pos, active):
    color = RED if active else WHITE
    text_surface = FONT.render(text, True, color)
    DISPLAYSURF.blit(text_surface, pos)

# Function to predict digit from image file
def predict_digit_from_file(file_path):
    image = cv2.imread(file_path, cv2.IMREAD_GRAYSCALE)
    image = cv2.resize(image, (28, 28))  # Resize to 28x28 pixels
    image = np.pad(image, (10, 10), 'constant', constant_values=0)  # Add padding
    image = cv2.resize(image, (28, 28)) / 255.0  # Normalize the image
    prediction = MODEL.predict(image.reshape(1, 28, 28, 1))
    label = str(LABELS[np.argmax(prediction)])
    return label

# Function to load user data
def load_user_data():
    if not os.path.exists(USER_DATA_FILE):
        return {}
    with open(USER_DATA_FILE, 'r') as file:
        return json.load(file)

# Function to save user data
def save_user_data(data):
    with open(USER_DATA_FILE, 'w') as file:
        json.dump(data, file)

# Main loop
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

        if mode == "login" or mode == "register":
            # Handle text input
            if event.type == KEYDOWN:
                if input_active == "username":
                    if event.key == K_BACKSPACE:
                        username = username[:-1]
                    elif event.key == K_RETURN:
                        if mode == "login":
                            input_active = "password"
                        else:  # In registration mode, switch to password field
                            input_active = "password"
                    else:
                        username += event.unicode
                elif input_active == "password":
                    if event.key == K_BACKSPACE:
                        password = password[:-1]
                    elif event.key == K_RETURN:
                        if mode == "login":

                            # Validate credentials
                            user_data = load_user_data()
                            if username in user_data and user_data[username] == password:
                                login_screen = False
                                welcome_message = f"Welcome, {username}!"
                                username = ""
                                password = ""
                                DISPLAYSURF.fill(BLACK)  # Clear the screen to remove login text
                                mode = "digit_board"
                            else:
                                username = ""
                                password = ""
                                input_active = "username"
                        else:  # Registration mode
                            user_data = load_user_data()
                            if username not in user_data:
                                user_data[username] = password
                                save_user_data(user_data)
                                mode = "login"  # Switch to login mode
                                username = ""
                                password = ""
                                input_active = "username"
                            else:
                                username = ""
                                password = ""
                                input_active = "username"
                                # Show message that username already exists (for simplicity, we'll just clear the fields)

                    else:
                        password += event.unicode

            # Render login or registration screen
            DISPLAYSURF.fill(BLACK)
            if mode == "login":
                render_text(f"Username: {username}", (50, 150), input_active == "username")
                render_text(f"Password: {'*' * len(password)}", (50, 250), input_active == "password")
                render_text("Press Enter to switch fields or submit", (50, 300), False)
                render_text("Press 'R' to register", (50, 350), False)
                render_text("Press 'O' to upload image", (50, 400), False)
            elif mode == "register":
                render_text(f"Username: {username}", (50, 150), input_active == "username")
                render_text(f"Password: {'*' * len(password)}", (50, 250), input_active == "password")
                render_text("Press Enter to switch fields or submit", (50, 300), False)
                render_text("Press 'L' to login", (50,350), False)
                render_text("Press 'O' to upload image", (50, 400), False)

            if event.type == KEYDOWN:
                if event.unicode == "R" and mode == "login":
                    mode = "register"
                    username = ""
                    password = ""
                    input_active = "username"
                elif event.unicode == "L" and mode == "register":
                    mode = "login"
                    username = ""
                    password = ""
                    input_active = "username"

        elif mode == "digit_board":
            welcome_surface = FONT.render(welcome_message, True, WHITE)
            welcome_rect = welcome_surface.get_rect(center=(WINDOWSIZEX // 2, 30))  # Position the welcome message
            DISPLAYSURF.blit(welcome_surface, welcome_rect)
            # Handle digit board drawing
            if event.type == MOUSEMOTION and iswriting:
                xcord, ycord = event.pos
                pygame.draw.circle(DISPLAYSURF, WHITE, (xcord, ycord), 4, 0)
                number_xcord.append(xcord)
                number_ycord.append(ycord)

            if event.type == MOUSEBUTTONDOWN:
                iswriting = True

            if event.type == MOUSEBUTTONUP:
                iswriting = False

                # Get bounding box
                if number_xcord and number_ycord:  # Ensure the lists are not empty
                    rect_min_x = max(min(number_xcord) - BOUNDARYINC, 0)
                    rect_max_x = min(max(number_xcord) + BOUNDARYINC, WINDOWSIZEX)
                    rect_min_y = max(min(number_ycord) - BOUNDARYINC, 0)
                    rect_max_y = min(max(number_ycord) + BOUNDARYINC, WINDOWSIZEY)

                    # Reset for the next digit
                    number_xcord = []
                    number_ycord = []

                    # Extract the digit image from the surface
                    img_arr = np.array(pygame.surfarray.pixels3d(DISPLAYSURF))[rect_min_x:rect_max_x, rect_min_y:rect_max_y, :].astype(np.uint8).transpose(1, 0, 2)

                    if img_arr.size == 0:
                        continue  # Skip further processing if the image is empty

                    if IMAGESAVE:
                        cv2.imwrite(f"image_{image_cnt}.png", img_arr)
                        image_cnt += 1

                    if PREDICT:
                        image = cv2.resize(img_arr, (28, 28))  # Resize to 28x28 pixels
                        image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)  # Convert to grayscale
                        image = np.pad(image, (10, 10), 'constant', constant_values=0)  # Add padding
                        image = cv2.resize(image, (28, 28)) / 255.0  # Normalize the image

                        # Predict the digit
                        prediction = MODEL.predict(image.reshape(1, 28, 28, 1))
                        label = str(LABELS[np.argmax(prediction)])

                        # Display the label
                        textSurface = FONT.render(label, True, RED, WHITE)
                        textRecObj = textSurface.get_rect()
                        textRecObj.left, textRecObj.top = rect_min_x, rect_max_y

                        DISPLAYSURF.blit(textSurface, textRecObj)

            if event.type == KEYDOWN:
                if event.unicode == "n":
                    DISPLAYSURF.fill(BLACK)
                if event.unicode == "O":
                    # Open file dialog to upload an image
                    uploaded_image_path = askopenfilename(title="Select an Image", filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp")])
                    if uploaded_image_path:
                        label = predict_digit_from_file(uploaded_image_path)
                        # Display the label on the screen
                        textSurface = FONT.render(f"Predicted: {label}", True, RED, WHITE)
                        textRecObj = textSurface.get_rect(center=(WINDOWSIZEX // 2, WINDOWSIZEY // 2))
                        DISPLAYSURF.blit(textSurface, textRecObj)
                elif event.key == K_ESCAPE:
                    # Go back to login screen
                    mode = "login"
                    uploaded_image_surface = None  # Clear uploaded image
                    DISPLAYSURF.fill(BLACK)  # Clear the display
                    number_xcord = []  # Clear drawn digits
                    number_ycord = []

    pygame.display.update()
