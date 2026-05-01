from PIL import Image
import os
import sys

# Get input from command line or stdin
if len(sys.argv) > 1:
    text = sys.argv[1].lower()
else:
    text = input("Enter scenes (comma separated): ").lower()

scenes = text.split(",")

character_map = {
    "boy": "assets/characters/boy.png",
    "girl": "assets/characters/girl.png"
}

background_map = {
    "park": "assets/backgrounds/park.jpg",
    "room": "assets/backgrounds/room.jpg"
}

if not os.path.exists("frames"):
    os.makedirs("frames")
else:
    # Clear old frames
    for f in os.listdir("frames"):
        os.remove(os.path.join("frames", f))

frame_count = 0

for scene in scenes:
    scene = scene.strip()
    character_path = None
    background_path = None

    for key in character_map:
        if key in scene:
            character_path = character_map[key]

    for key in background_map:
        if key in scene:
            background_path = background_map[key]

    if not character_path or not background_path:
        print(f"Skipping invalid scene: {scene}")
        continue

    # Open images with RGBA fix
    background = Image.open(background_path).convert("RGBA")
    character = Image.open(character_path).convert("RGBA").resize((300, 500))

    for i in range(20):
        frame = background.copy()
        # Movement logic
        position = (50 + i*10, 150)
        frame.paste(character, position, character)
        frame.save(f"frames/frame_{frame_count:04d}.png")
        frame_count += 1

print(f"Multi-scene frames ready! Total frames: {frame_count}")
