#!/bin/bash

# This chunky little beastie will detect text in images and write into a text file

#USAGE: 
# Place this .sh file in the image file directory
# Make sure the .sh file is executable (chmod, buddy)
# Make sure the LLM is available - locally or on the local network - {OLLAMA_HOST} variable
# Create "txtfiles" and "thumbnails" directories in the images directory
# Run the .sh file 

shopt -s nullglob dotglob  # Include hidden files (dotfiles) and skip empty directories

# Pre-count ONLY regular files (not directories, not . or ..)
total_files=$(find . -maxdepth 1 -type f -not -name '.' -not -name '..' | wc -l)
total_files=$((total_files - 0))  #... I had trouble counting
# Initialize counter
current_file=1

for file in *; do
    # Skip the current (.), parent (..) directory, the shell script and maintenance directories
    # group1, 2, 3 are for storing images processing hundreds of images takes a while
    # Recommend 230-250 images in one sitting - takes about 30 mins on my broke a$$ machine)
    [[ "$file" == "." || "$file" == ".." || "$file" == "imgtotxt.sh" || "$file" == "notscanned" || "$file" == "txtfiles" || "$file" == "thumbnails" ]] && continue
    
#    echo " "
    echo "---------------------------------------------------------"
#    echo " "
    # Extract base filename (without extension) - works for most cases
    base="${file%.*}"
    # Show current count (e.g., "Processing: image.jpg (5 of 320)")
    echo "$(date +'%Y%m%d:%H:%M:%S') | Processing: $file ($current_file of $total_files)"
#    echo "Processing: $file ($current_file of $total_files)"
    OLLAMA_HOST=192.168.1.12:11434 ollama run deepseek-ocr:latest "./$file\nFree OCR." > ./txtfiles/$base.txt
#    echo "Processing: $file"
#    OLLAMA_HOST=192.168.1.12:11434 ollama run glm-ocr:bf16 Text Recognition: ./$file

    current_file=$((current_file + 1))

    sleep 3  # Wait 3 seconds before next file
done
echo " "
echo "---------------------------------------------------------"
echo " "

