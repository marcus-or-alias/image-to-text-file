import os
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk

# activate the environment!

class ImageTextApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image & Text Viewer")
        self.root.geometry("850x600")
        
        # Initialize directory variables
        self.image_dir = None
        self.text_dir = None
        self.image_files = []
        self.current_index = 0
        self.original_text = None
        self.file_name = None

        # Top frame for file name labels
        top_frame = ttk.Frame(root)
        top_frame.pack(fill=tk.X, pady=5)
        
        self.image_name_label = ttk.Label(top_frame, text="Image: ")
        self.text_name_label = ttk.Label(top_frame, text="Text: ")
        self.image_name_label.pack(side=tk.LEFT)
        self.text_name_label.pack(side=tk.LEFT)

        # Main frame for content
        main_frame = ttk.Frame(root)
        main_frame.pack(fill=tk.BOTH, expand=True, pady=5)

        # Left panel: image display
        image_frame = ttk.Frame(main_frame)
        image_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 5))
        
        self.image_label = ttk.Label(image_frame)
        self.image_label.pack(pady=5, fill=tk.BOTH, expand=True)

        # Right panel: text editor
        text_frame = ttk.Frame(main_frame)
        text_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0))
        
        # Text area with scrollbar
        text_container = ttk.Frame(text_frame)
        text_container.pack(fill=tk.BOTH, expand=True)
        
        self.text_widget = tk.Text(text_container, wrap=tk.WORD, height=15)
        self.text_widget.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.text_scrollbar = ttk.Scrollbar(text_container, command=self.text_widget.yview)
        self.text_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.text_widget.config(yscrollcommand=self.text_scrollbar.set)

        # Bottom frame for navigation controls
        control_frame = ttk.Frame(root)
        control_frame.pack(fill=tk.X, pady=5)
        
        # Directory selection button
        select_btn = ttk.Button(control_frame, text="Select Directories", command=self.select_directories)
        select_btn.pack(side=tk.LEFT, padx=10)
        
        # Navigation buttons
        self.prev_btn = ttk.Button(control_frame, text="Previous", command=self.load_prev, state=tk.DISABLED)
        self.prev_btn.pack(side=tk.LEFT, padx=10)
        
        self.next_btn = ttk.Button(control_frame, text="Next", command=self.load_next, state=tk.DISABLED)
        self.next_btn.pack(side=tk.LEFT, padx=10)
        
        # Text controls
        save_btn = ttk.Button(control_frame, text="Save", command=self.save_text)
        save_btn.pack(side=tk.LEFT, padx=10)
        
        cancel_btn = ttk.Button(control_frame, text="Cancel", command=self.cancel_text)
        cancel_btn.pack(side=tk.LEFT, padx=10)
        
        # Exit button
        exit_btn = ttk.Button(control_frame, text="Exit", command=self.root.quit)
        exit_btn.pack(side=tk.RIGHT, padx=10)

    def select_directories(self):
        """Select image and text directories"""
        self.image_dir = filedialog.askdirectory(title="Select Image Directory (JPG files)")
        self.text_dir = filedialog.askdirectory(title="Select Text Directory (TXT files)")
        
        if self.image_dir and self.text_dir:
            # Load available images
            self.image_files = [f for f in os.listdir(self.image_dir) if f.lower().endswith('.jpg')]
            self.image_files.sort()
            
            if self.image_files:
                self.current_index = 0
                self.load_image_and_text()
                self.prev_btn.config(state=tk.DISABLED)
                self.next_btn.config(state=tk.NORMAL)
            else:
                messagebox.showwarning("No Images Found", "No JPG files found in the selected image directory")
                self.image_name_label.config(text="Image: No images found")
                self.text_name_label.config(text="Text: No text files found")
        else:
            messagebox.showwarning("Invalid Selection", "Please select both image and text directories")

    def load_image_and_text(self):
        """Load an image and its corresponding text"""
        if self.image_files:
            filename = self.image_files[self.current_index]
            self.file_name = filename
            
            # Load and resize image to fit in left panel
            img_path = os.path.join(self.image_dir, filename)
            try:
                img = Image.open(img_path)
                img = img.convert("RGB")
                
                # Get the dimensions of the image label
                label_width = self.image_label.winfo_width()
                label_height = self.image_label.winfo_height()
                
                # If we can't get dimensions, use a reasonable default
                if label_width == 0 or label_height == 0:
                    label_width = 400
                    label_height = 300
                
                # Resize image to fit within the panel while maintaining aspect ratio
                img.thumbnail((label_width, label_height), Image.Resampling.LANCZOS)
                
                photo_img = ImageTk.PhotoImage(img)
                self.image_label.configure(image=photo_img)
                self.image_label.image = photo_img  # Keep a reference
                
            except Exception as e:
                messagebox.showerror("Image Load Error", f"Failed to load image: {str(e)}")
                return
            
            # Load text
            text_path = os.path.join(self.text_dir, filename[:-4] + ".txt")
            if os.path.exists(text_path):
                try:
                    with open(text_path, 'r') as f:
                        text = f.read()
                    self.original_text = text
                    self.text_widget.delete(1.0, tk.END)
                    self.text_widget.insert(1.0, text)
                except Exception as e:
                    messagebox.showerror("Text Load Error", f"Failed to load text: {str(e)}")
            else:
                messagebox.showwarning("Text Not Found", f"Text file {filename[:-4]}.txt not found in text directory")
                self.original_text = ""
                self.text_widget.delete(1.0, tk.END)
                self.text_widget.insert(1.0, "No text file found for this image")
        
        # Update labels
        self.image_name_label.config(text=f"Image: {self.file_name}")
        self.text_name_label.config(text=f"Text: {self.file_name[:-4]}.txt")

    def load_prev(self):
        """Load previous image"""
        if self.image_files and self.current_index > 0:
            self.current_index -= 1
            self.load_image_and_text()
            if self.current_index == 0:
                self.prev_btn.config(state=tk.DISABLED)
            self.next_btn.config(state=tk.NORMAL)

    def load_next(self):
        """Load next image"""
        if self.image_files and self.current_index < len(self.image_files) - 1:
            self.current_index += 1
            self.load_image_and_text()
            if self.current_index == len(self.image_files) - 1:
                self.next_btn.config(state=tk.DISABLED)
            self.prev_btn.config(state=tk.NORMAL)

    def save_text(self):
        """Save edited text to file"""
        if self.image_files and self.file_name:
            text_path = os.path.join(self.text_dir, self.file_name[:-4] + ".txt")
            try:
                with open(text_path, 'w') as f:
                    f.write(self.text_widget.get(1.0, tk.END))
                messagebox.showinfo("Save Successful", f"Text saved to: {text_path}")
            except Exception as e:
                messagebox.showerror("Save Error", f"Failed to save text: {str(e)}")

    def cancel_text(self):
        """Revert text to original"""
        if self.original_text is not None:
            self.text_widget.delete(1.0, tk.END)
            self.text_widget.insert(1.0, self.original_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageTextApp(root)
    
    # Initially disable navigation buttons
    app.prev_btn.config(state=tk.DISABLED)
    app.next_btn.config(state=tk.DISABLED)
    
    root.mainloop()
