 ArUco Marker Generator and Detector

Two small Python scripts using OpenCV:

- `generate_marker.py` creates an ArUco marker image.
- `detect_markers.py` detects ArUco markers live from a webcam.

Both use the `DICT_6X6_250` dictionary (6×6-bit markers, IDs 0–249).

## Requirements

- Python 3
- OpenCV 4.7 or newer
- A webcam (for detection)

```bash
pip install "opencv-python>=4.7"
```

Use `opencv-python`, not `opencv-python-headless`, because the detector needs to open a window.

## Usage

### 1. Generate a marker

```bash
python generate_marker.py
```

This saves marker **ID 40**, 400×400 pixels, as `marker150.png` in the current folder and prints its full path.

To make a different marker, change the ID (`40`) or size (`400`) in this line:

```python
img = cv2.aruco.generateImageMarker(dictionary, 40, 400)
```

Note that the filename `marker150.png` does not update automatically and does not match the default ID.

### 2. Detect markers

```bash
python detect_markers.py
```

Show the marker to the camera. Detected markers are outlined and labeled with their ID. Press **Esc** to quit.

## Tips

- Leave a white margin around the marker when printing or displaying it. The generated image has none, and detection can fail against a dark background.
- Keep the marker flat, well lit and in focus, and avoid screen or paper glare.

## Troubleshooting

| Problem | Possible fix |
|---|---|
| `module 'cv2.aruco' has no attribute 'ArucoDetector'` | Upgrade OpenCV to 4.7 or newer. |
| The program exits immediately | The camera could not be read. Close other apps using it, check permissions, or try `cv2.VideoCapture(1)`. |
| The marker is not detected | Add a white border, improve lighting, and check that both scripts use the same dictionary. |
