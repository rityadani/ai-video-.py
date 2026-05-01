import imageio
import os
import re

frames_dir = "frames"
frame_files = [f for f in os.listdir(frames_dir) if f.endswith(".png")]

# Sort frames numerically
frame_files.sort(key=lambda x: [int(c) if c.isdigit() else c for c in re.split('([0-9]+)', x)])

frames = []
for filename in frame_files:
    frames.append(imageio.v2.imread(os.path.join(frames_dir, filename)))

if frames:
    if not os.path.exists("output"):
        os.makedirs("output")
    imageio.mimsave("output/video.mp4", frames, fps=8)
    print(f"Video created with {len(frames)} frames!")
else:
    print("No frames found to create video.")
