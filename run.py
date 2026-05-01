import os
import sys

python_path = sys.executable

print("Starting Day 1 Process...")
os.system(f'"{python_path}" main.py')
os.system(f'"{python_path}" video.py')

print("Done! Check output/video.mp4")
