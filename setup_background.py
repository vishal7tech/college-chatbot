# This script helps you set up the background image
# Please copy your uploaded image to: static/background.jpg

import os
import shutil

print("Background Setup Instructions:")
print("=" * 40)
print("1. Your uploaded image needs to be placed in the static folder")
print("2. The image should be named 'background.jpg'")
print("3. Path: c:/Users/ACER/OneDrive/Desktop/yash/static/background.jpg")
print("")
print("Current static folder contents:")
if os.path.exists('static'):
    for file in os.listdir('static'):
        print(f"  - {file}")
else:
    print("  Static folder not found!")

print("\nThe website is ready to display your background image once it's placed correctly.")
print("Website URL: http://127.0.0.1:8080")
