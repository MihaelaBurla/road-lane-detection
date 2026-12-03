Road Lane Detection
A Python computer vision project that detects road lane markings in a video using OpenCV and NumPy.
Overview
The script reads a road video, processes each frame, and estimates the left and right lane lines. It displays intermediate processing steps as well as a final view with the detected lane lines projected onto the original frame.
How it works
The current implementation:
1. Reads frames from the input video and resizes them to 500 × 250 pixels.
2. Converts each frame to grayscale.
3. Defines a trapezoid-shaped region of interest around the road.
4. Applies a perspective transform to obtain a top-down view.
5. Blurs the transformed image and applies Sobel filters to highlight edges.
6. Thresholds the edge image and separates detected points into left and right halves.
7. Fits a line to the points on each side and projects the estimated lane lines back onto the video frame.
8. Displays processing windows and a final frame with the detected lanes.
Requirements
- Python 3
- OpenCV
- NumPy
