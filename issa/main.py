# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

# 1
import cv2
import numpy as np
# 1
cam = cv2.VideoCapture('Lane Detection Test Video-01 (1).mp4')

while True:

    ret, frame = cam.read()

    if ret is False:
        print("Error")
        break
    # cv2.imshow('Original', frame)
    # 2
    re_frame1 = cv2.resize(frame, (500, 250))

    height = re_frame1.shape[0]
    width = re_frame1.shape[1]
    # 3
    re_frame = cv2.cvtColor(re_frame1, cv2.COLOR_BGR2GRAY)
    # cv2.imshow("small",re_frame)

    # 4
    upper_left = (int(width * 0.53), int(height * 0.76))
    lower_left = (0, height)
    upper_right = (int(width * 0.47), int(height * 0.76))
    lower_right = (width, height)

    pct = np.array([upper_right, upper_left, lower_right, lower_left], dtype=np.int32)

    img = np.zeros((250, 500), dtype=np.uint8)
    trapezoid = cv2.fillConvexPoly(img, pct, 1)
    road = re_frame*trapezoid
    # cv2.imshow("Trapezoid",trapezoid * 255)
    # cv2.imshow("Road", road)

    # 5
    trapezoid_bounds = pct
    frame_bounds = np.array([(0, 0), (width, 0), (width, height), (0, height)], dtype=np.int32)
    frame_bounds = np.float32(frame_bounds)
    trapezoid_bounds = np.float32(trapezoid_bounds)

    M = cv2.getPerspectiveTransform(trapezoid_bounds, frame_bounds)
    top_down = cv2.warpPerspective(road, M, (width, height))
    # cv2.imshow("Top-Down", top_down)

    # 6
    blur = cv2.blur(top_down, ksize=(5, 5))
    # cv2.imshow('Blur', blur)

    # 7
    sobel_vertical = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])
    sobel_horizontal = np.transpose(sobel_vertical)
    result_ver = cv2.filter2D(np.float32(blur), -1, sobel_vertical)
    result_hor = cv2.filter2D(np.float32(blur), -1, sobel_horizontal)
    sob = cv2.convertScaleAbs(result_hor)
    # cv2.imshow('Sobel', sob)
    matrix = np.sqrt(result_ver*result_ver + result_hor*result_hor)
    matrix = cv2.convertScaleAbs(matrix)
    sobel = cv2.convertScaleAbs(matrix)
    cv2.imshow("Sobel", sobel)

    # 8

    _, blackimg = cv2.threshold(sobel, 90, 255, cv2.THRESH_BINARY)
    cv2.imshow('Blackimg', blackimg)

    # 9
    # a
    copyframe = blackimg.copy()
    w = int(500*0.1)
    copyframe[0:w, (500-w):500] = 0
    # cv2.imshow('copy', copyframe)
    # b
    white_points = np.argwhere(copyframe > 0)  # (y,x)
    x_coordinates = white_points[:, 1]
    y_coordinates = white_points[:, 0]
    mid_x = width // 2

    left_xs = x_coordinates[x_coordinates < mid_x]
    left_ys = y_coordinates[x_coordinates < mid_x]

    right_xs = x_coordinates[x_coordinates >= mid_x]
    right_ys = y_coordinates[x_coordinates >= mid_x]

    # 10

    linel = np.polynomial.polynomial.polyfit(left_xs, left_ys, deg=1)
    liner = np.polynomial.polynomial.polyfit(right_xs, right_ys, deg=1)

    left_top_y = height
    left_top_x = (left_top_y-linel[0])/linel[1]
    left_bottom_y = 0
    left_bottom_x = (left_bottom_y-linel[0])/linel[1]
    right_top_y = height
    right_top_x = (right_top_y-liner[0])/liner[1]
    right_bottom_y = 0
    right_bottom_x = (right_bottom_y-liner[0])/liner[1]

    left_top = (0, 0)
    left_bottom = (0, 0)
    right_top = (0, 0)
    right_bottom = (0, 0)

    if (-10 ** 8 <= left_top_x <= 10 ** 8) or (-10 ** 8 <= left_bottom_x <= 10 ** 8) or (-10 ** 8 <= right_top_x <= 10 ** 8) or (-10 ** 8 <= right_bottom_x <= 10 ** 8):
        left_top = int(left_top_x), int(left_top_y)
        left_bottom = int(left_bottom_x), int(left_bottom_y)
        right_top = int(right_top_x), int(right_top_y)
        right_bottom = int(right_bottom_x), int(right_bottom_y)

    cv2.line(blackimg, left_top, left_bottom, (200, 0, 0), 5)
    cv2.line(blackimg, right_top, right_bottom, (100, 0, 0), 5)
    cv2.line(blackimg, (int(width/2), 0), (int(width/2), height), (255, 0, 0), 1)
    cv2.imshow("line", blackimg)

    # 11
    blackframe = np.zeros((250, 500), dtype=np.uint8)
    cv2.line(blackframe, left_top, left_bottom, (255, 0, 0), 3)
    trapez = cv2.getPerspectiveTransform(frame_bounds, trapezoid_bounds)
    trapezz = cv2.warpPerspective(blackframe, trapez, (width, height))
    cv2.imshow("Black", trapezz)
    whitepoints = np.argwhere(trapezz > 1)  # (y,x)
    x_coordinates_left = whitepoints[:, 1]
    y_coordinates_left = whitepoints[:, 0]

    blackframe2 = np.zeros((250, 500), dtype=np.uint8)
    cv2.line(blackframe2, right_top, right_bottom, (255, 0, 0), 3)
    trapezz2 = cv2.warpPerspective(blackframe2, trapez, (width, height))
    cv2.imshow("Black2", trapezz2)
    whitepoints1 = np.argwhere(trapezz2 > 1)  # (y,x)
    x_coordinates_right = whitepoints1[:, 1]
    y_coordinates_right = whitepoints1[:, 0]

    original_frame = re_frame1.copy()
    original_frame[y_coordinates_right, x_coordinates_right] = (0, 250, 0)
    original_frame[y_coordinates_left, x_coordinates_left] = (50, 50, 250)

    cv2.imshow("Final", original_frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cam.release()
cv2.destroyAllWindows()
