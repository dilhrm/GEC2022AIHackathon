import os # For managing directories and accessing files from those directories
import shutil # For copying images from one directory to another
import random # To randmize the selection of image 

# Mounting your google drive to access the images
from google.colab import drive
drive.mount('/content/gdrive') 

# Creating specific folders in 'Training', 'Validation' and 'Testing'
base_path = '/content/gdrive/Shareddrives/GEC/Students/Team 5/dataset' # EDIT THIS PATH
folders = ['Training', 'Validation', 'Testing']

for dir in folders:
    path = os.path.join(base_path, dir)
    """
    for letter in 'FR': # looping through all the directory names
        full_path = os.path.join(path, letter)
        os.mkdir(full_path)
    """
# Note that all the folders created rn will be empty
# base_path =

for letter in "RF":
    directory = os.path.join(base_path, letter)
    imgs = os.listdir(directory)

    # Making a list of numbers that we will associate with each image in one
    # folder
    rand_list = list(range(1, len(imgs) + 1))
    # Randomizing the list of numbers for a fair distribution
    random.shuffle(rand_list)

    i = 1

    for filename in imgs:
        source = os.path.join(directory, filename) # image path
        num = rand_list[i - 1] # Associated random number
        i += 1

        # Training Data
        if num <= int(0.6 * len(imgs)): # Condition on associated random number
            # If the condition is satisfied, a copy of the image is made in
            # this destination path
            destination = os.path.join(base_path, 'Training' + '/' + letter)
            shutil.copy(source, destination)

        # Validation Data
        elif .6 * len(imgs) < num <= 0.8 * len(imgs):
            # If the condition is satisfied, a copy of the image is made in
            # this destination path
            destination = os.path.join(base_path, 'Validation' + '/' + letter)
            shutil.copy(source, destination)

        # Testing Data
        else:
            # If both conditions are not satisfied, a copy of the image is made
            # in this destination path
            destination = os.path.join(base_path, 'Testing' + '/' + letter)
            shutil.copy(source, destination)