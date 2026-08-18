# YOLO Webcam Test

Quick test script to confirm YOLO object detection works on your machine before we move to training on our own mannequin/tent dataset.

## Setup
1. Install Python 3 if you don't have it
2. In this folder, run:
   pip3 install -r requirements.txt

## Run it
   python3 yolo_test.py

A window will open showing your webcam with live bounding boxes around whatever it recognizes (generic objects for now, not our targets yet - that comes after we fine-tune on our own data).

Press 'q' in the video window to quit.

## Troubleshooting
- **Camera permission error / black window**: go to System Settings > Privacy & Security > Camera and enable access for Terminal (or whatever app/IDE you're running it from)
- **"No module named ultralytics"**: the pip install above didn't run or didn't finish - rerun it
- First run downloads a small model file (~6MB) automatically, that's normal
