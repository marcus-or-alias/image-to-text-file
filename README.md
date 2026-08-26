Introduction: imagetotxtfile

A proof-of-concept AI/OCR project - single user - could do with a little polish but could work at production level (llama.cpp)

The BASH script (imgtotxt.sh) Uses a local network OCR LLM (deepseek-ocr:latest) via Ollama server scan a directory of images, recognise the text in each image and write the text from each image to individual text files. 
A program (imgtonaills.py) gives the user the option to generate image thumbnails (for website listings?)
A program (imgtetedit.py) to enable viewing the directory of images and editing / saving the associated text file.

see appdesignvision.png and imageandtextviewer.png in imageToTextFiles directory.

Directions - but first the directory structure...

/imageToTextFiles
| / env (dummy environment, no content to save space!)
| /images1
  | / thumbnails
  | / textfiles
  | (a bunch of images you want to convert to text)
| appdesignvision.png
| imageandtextviewer.png
| imgtotxt.sh
| imgtonails.py
| imgtxtedit.py
| READ.ME
| requirements.txt

Directions:

Create an environment env in the imageToTextFiles directory

Activate the environment
bash - source env/bin/activate 

run requirements.txt

----

imgtotxt.sh:

 - Place a **copy** of imgtotxt.sh in your images directory
 - cd into the images directory
 - You may need to edit the imgtotxt.sh {OLLAMA_HOST} variable to make sure the LLM is available locally or on the local network
 - Create "txtfiles" and "thumbnails" directories in the images directory
 - Run the images directory version of ./imgtotxt.sh to call the local network OCR LLM to scan the dirctory

Text files from the images will appear in the textfiles folder. [see WARNING below about filling up your hard drive]
The text files will have the same file name as the image, but have a .txt filetype

cd.. back to the imageToTextFiles directory.

----

imgtonails.py:

Edit the imgtonails.py and change the location of the images directory and the thumbnails directory

    SOURCE_DIR = '/home/yadayadayada/imageToTextFile/images1'             # The folder containing your high-res images
    TARGET_DIR = '/home/yadayadayada/imageToTextFile/images1/thumbnails'  # The folder where thumbnails will be saved

Run imgtonails.py to generate the thumbnails

----

imgtxtedit.py: 

Run the imgtxtedit.py.  

 - Click on the 'Set Directories' button
 - choose the image and text file directories.
 - Cycle though the image directory image / text file pairs using Previous and Next buttons
 - Edit / Save / Cancel (edit) the content of the text files.

----
 
WARNING: 

Sometimes OCR LLM's get 'confused' and repeat the output, steadily producing a large .txt file. If your image takes more than a minute or so to process, press CTRL-C once. This will skip the current image and move on to the next image in the directory. If you want to abort the whole run of imgtotxt.sh press CTRL-C twice.
