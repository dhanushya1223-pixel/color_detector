import cv2
import numpy as np
import pandas as pd

# Global variables
clicked = False
r = g = b = x_pos = y_pos = 0

# Load the color data
index = ["color", "color_name", "hex", "R", "G", "B"]
csv = pd.read_csv('colors.csv', names=index, header=None)

def draw_function(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDBLCLK:
        global b, g, r, x_pos, y_pos, clicked
        clicked = True
        x_pos = x
        y_pos = y
        b, g, r = frame[y, x]
        b = int(b)
        g = int(g)
        r = int(r)

def get_color_name(R, G, B):
    minimum = 10000
    cname = ""
    for i in range(len(csv)):
        d = abs(R - int(csv.loc[i, "R"])) + abs(G - int(csv.loc[i, "G"])) + abs(B - int(csv.loc[i, "B"]))
        if d <= minimum:
            minimum = d
            cname = csv.loc[i, "color_name"]
    return cname

# Initialize the webcam
cap = cv2.VideoCapture(0)
print("Attempting to access the camera...") # NEW LINE

# Check if the camera opened successfully
if not cap.isOpened(): # NEW LINE
    print("Error: Cannot open camera. Please check permissions or if it is being used by another app.") # NEW LINE
    exit() # NEW LINE


cv2.namedWindow('Color Detection')
cv2.setMouseCallback('Color Detection', draw_function)

while True:
    ret, frame = cap.read()
    
    # If a frame was not received, ret will be False
    if not ret:
        print("Error: Can't receive frame (stream end?). Exiting ...")
        break

    if clicked:
        rec_start = (20, 20)
        rec_end = (750, 60)
        cv2.rectangle(frame, rec_start, rec_end, (b, g, r), -1)

        color_name = get_color_name(r, g, b)
        text = f'{color_name} | R={r} G={g} B={b}'

        text_color = (0, 0, 0) if r + g + b >= 600 else (255, 255, 255)
        cv2.putText(frame, text, (50, 50), 2, 0.8, text_color, 2, cv2.LINE_AA)

    cv2.imshow('Color Detection', frame)

    if cv2.waitKey(20) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()