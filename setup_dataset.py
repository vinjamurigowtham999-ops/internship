import os
import shutil
import random

# Correct SOURCE path
SOURCE = os.path.join("dataset", "archive (3)", "gaussian_filtered_images", "gaussian_filtered_images")
# Destination folders
TRAIN_DR = "dataset/train/DR"
TRAIN_NO_DR = "dataset/train/No_DR"
VAL_DR = "dataset/val/DR"
VAL_NO_DR = "dataset/val/No_DR"

# Create folders if not exist
for folder in [TRAIN_DR, TRAIN_NO_DR, VAL_DR, VAL_NO_DR]:
    os.makedirs(folder, exist_ok=True)

def split_and_copy(src_folder, is_dr):
    images = os.listdir(src_folder)
    random.shuffle(images)

    split = int(0.8 * len(images))  # 80% train, 20% val

    train_images = images[:split]
    val_images = images[split:]

    for img in train_images:
        shutil.copy(os.path.join(src_folder, img),
                    TRAIN_DR if is_dr else TRAIN_NO_DR)

    for img in val_images:
        shutil.copy(os.path.join(src_folder, img),
                    VAL_DR if is_dr else VAL_NO_DR)

# No_DR class
split_and_copy(os.path.join(SOURCE, "No_DR"), is_dr=False)

# Combine all DR classes
for folder in ["Mild", "Moderate", "Severe", "Proliferate_DR"]:
    split_and_copy(os.path.join(SOURCE, folder), is_dr=True)

print("Dataset setup completed successfully!")