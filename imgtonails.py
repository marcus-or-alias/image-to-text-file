import os
from PIL import Image

# activate the environment!

def generate_thumbnails(input_folder, output_folder, size=(256, 256)):
    # 1. Create the output folder if it doesn't exist
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
        print(f"Created directory: {output_folder}")

    # 2. Define supported image extensions
    valid_extensions = ('.jpg', '.jpeg', '.png', '.webp', '.bmp', '.tiff')

    # 3. Loop through all files in the input folder
    for filename in os.listdir(input_folder):
        if filename.lower().endswith(valid_extensions):
            input_path = os.path.join(input_folder, filename)
            output_path = os.path.join(output_folder, filename)

            try:
                # 4. Open the image
                with Image.open(input_path) as img:
                    # Create a copy to ensure the original object isn't modified 
                    # (though since we save to a new folder, this is just extra safety)
                    thumb = img.copy()
                    
                    # 5. Generate the thumbnail
                    # .thumbnail() modifies the image in-place and maintains aspect ratio
                    thumb.thumbnail(size)
                    
                    # 6. Save to the new folder with the original filename
                    thumb.save(output_path)
                    print(f"Processed: {filename}")
                    
            except Exception as e:
                print(f"Error processing {filename}: {e}")
        else:
            print(f"Skipping {filename} (Not a supported image)")

if __name__ == "__main__":
    # --- CONFIGURATION ---
    livehere = os.getcwd()
    print(livehere)
    # SOURCE_DIR = '/home/mark/ollamatestarea/2025_03'   # The folder containing your high-res images
    # TARGET_DIR = '/home/mark/ollamatestarea/2025_03/thumbnails'     # The folder where thumbnails will be saved
    SOURCE_DIR = '/home/mark/ollama/imageToTextFile/images1'   # The folder containing your high-res images
    TARGET_DIR = '/home/mark/ollama/imageToTextFile/images1/thumbnails'     # The folder where thumbnails will be saved
    THUMB_SIZE = (256, 256)       # The maximum width/height
    # ---------------------

    # Ensure the source directory exists before running
    if os.path.exists(SOURCE_DIR):
        generate_thumbnails(SOURCE_DIR, TARGET_DIR, THUMB_SIZE)
        print("\nDone! All thumbnails are in the 'thumbnails' folder.")
    else:
        print(f"Error: The folder '{SOURCE_DIR}' was not found.")
