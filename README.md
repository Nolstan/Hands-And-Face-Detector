# Real-time Hand and Face Landmark Detection

This project uses OpenCV and Google's MediaPipe library to perform real-time, simultaneous hand and face landmark detection from a webcam feed. It visualizes the detected landmarks and connections on the video stream.

 
*(Note: You can replace this with a real screenshot of your application running)*

## Features

*   **Simultaneous Detection:** Detects both hands and faces in the same video frame.
*   **Multi-person Support:** Capable of tracking up to 4 hands and 2 faces by default.
*   **Real-time Visualization:** Overlays the detected landmarks and connections (tessellation for faces, skeleton for hands) directly onto the live video stream.
*   **Configurable:** Easily adjust detection and tracking confidence thresholds within the code.

## Requirements

*   Python 3.7+
*   OpenCV
*   MediaPipe

## Installation

1.  **Clone the repository or download the project files.**

2.  **Install the required Python packages.**
    Open your terminal or command prompt and run the following command:

    ```bash
    pip install opencv-python mediapipe
    ```

## Usage

1.  Make sure you have a webcam connected to your computer.

2.  Navigate to the project directory in your terminal.

3.  Run the main script:

    ```bash
    python main.py
    ```

4.  A window titled "Face and Hands" will open, showing your webcam feed with the detected landmarks.

5.  To stop the application, press the **'q'** key while the video window is active.

## Code Overview

*   **Initialization:** The script initializes OpenCV's `VideoCapture`, and MediaPipe's `Hands` and `FaceMesh` solutions.
*   **Main Loop:** The script reads frames from the webcam in a `while` loop.
*   **Processing:** Each frame is flipped horizontally (for a mirror-like view) and converted from BGR to RGB color space, which is required by MediaPipe.
*   **Detection:** The RGB frame is processed by both the `hands` and `face_mesh` models to find landmarks.
*   **Drawing:** If landmarks are detected, MediaPipe's drawing utilities are used to overlay the hand connections and face tessellation onto the original frame.
*   **Display:** The final frame with the overlays is displayed in a window.