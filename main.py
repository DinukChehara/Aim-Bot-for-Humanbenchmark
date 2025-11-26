import cv2
import mss
import matplotlib
import numpy as np
import pyautogui

template_bgr = cv2.imread("template.png")
template_gray = cv2.cvtColor(template_bgr, cv2.COLOR_BGR2GRAY)
h,w = template_gray.shape

def get_move_to_pos(input_image):
    input_img_gray = cv2.cvtColor(input_image, cv2.COLOR_BGR2GRAY)

    result = cv2.matchTemplate(input_img_gray, template_gray, cv2.TM_CCOEFF_NORMED)

    min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

    if max_val >= 0.8:
        top_left = max_loc

        x = top_left[0] + w // 2
        y = top_left[1] + h // 2

        return x,y
    else:
        None

while True:
    ss = pyautogui.screenshot()
    img = np.array(ss)
    pos = get_move_to_pos(img)

    print(pos)
    if pos != None:
        pyautogui.moveTo(pos[0], pos[1])
        pyautogui.leftClick()