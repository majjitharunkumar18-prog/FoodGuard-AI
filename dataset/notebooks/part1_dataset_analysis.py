
# ==================================================
# FOODGUARD AI
# PART 1 - DATASET ANALYSIS
# ==================================================

import os
from collections import Counter

print("=" * 50)
print("          FOODGUARD AI")
print("       DATASET ANALYSIS")
print("=" * 50)

# Dataset location
DATASET_PATH = "/content/drive/MyDrive/FOODGUARD_AI/dataset/raw"

# Supported image formats
IMAGE_EXTENSIONS = (
    ".jpg", ".jpeg", ".png", ".bmp", ".webp"
)

class_counts = Counter()
total_images = 0

if not os.path.exists(DATASET_PATH):
    print("Dataset folder not found!")
    print("Please check your Google Drive path.")

else:
    for root, dirs, files in os.walk(DATASET_PATH):

        images = [
            file for file in files
            if file.lower().endswith(IMAGE_EXTENSIONS)
        ]

        if images:
            class_name = os.path.basename(root)
            class_counts[class_name] += len(images)
            total_images += len(images)

    print("\nCLASS-WISE IMAGE COUNT")
    print("-" * 50)

    for name, count in sorted(class_counts.items()):
        print(f"{name:<25}: {count}")

    print("\nDATASET SUMMARY")
    print("-" * 50)
    print("Total Classes:", len(class_counts))
    print("Total Images :", total_images)

    if total_images > 0:
        print("\nDataset analysis completed!")
    else:
        print("\nNo images found!")
