#Requirements
#Python 3.x
#Pillow (PIL) library: pip install pillow
#NumPy: pip install numpy

#Features
#Image Loading/Saving: Open and save images in various formats (PNG, JPEG, BMP)
#Pixel Operations:
#XOR encryption/decryption (uses a numeric key)

#Pixel shuffling (uses a seed for reproducibility)
#Color inversion
#Add/subtract/multiply constants to pixel values
#GUI Elements:
#Side-by-side image comparison (original vs modified)

#Operation selection with radio buttons
#Parameter input for operations
#Progress bar for long operations
#Status bar

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image, ImageTk
import numpy as np
import random

class ImageEncryptorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Pixel Encryption Tool")
        self.root.geometry("800x600")
        
        # Variables
        self.original_image = None
        self.modified_image = None
        self.key = None
        
        # Create UI
        self.create_widgets()
        
    def create_widgets(self):
        # Frame for image display
        self.image_frame = tk.Frame(self.root)
        self.image_frame.pack(pady=10, fill=tk.BOTH, expand=True)
        
        # Original image label
        self.original_label = tk.Label(self.image_frame, text="Original Image", borderwidth=2, relief="groove")
        self.original_label.pack(side=tk.LEFT, padx=10, fill=tk.BOTH, expand=True)
        
        # Modified image label
        self.modified_label = tk.Label(self.image_frame, text="Modified Image", borderwidth=2, relief="groove")
        self.modified_label.pack(side=tk.RIGHT, padx=10, fill=tk.BOTH, expand=True)
        
        # Control panel
        self.control_frame = tk.Frame(self.root)
        self.control_frame.pack(pady=10, fill=tk.X)
        
        # Load button
        self.load_btn = tk.Button(self.control_frame, text="Load Image", command=self.load_image)
        self.load_btn.pack(side=tk.LEFT, padx=5)
        
        # Save button
        self.save_btn = tk.Button(self.control_frame, text="Save Image", command=self.save_image)
        self.save_btn.pack(side=tk.LEFT, padx=5)
        
        # Operation selection
        self.operation_var = tk.StringVar()
        self.operation_var.set("xor")
        
        operations = [
            ("XOR Encryption", "xor"),
            ("Pixel Shuffle", "shuffle"),
            ("Invert Colors", "invert"),
            ("Add Constant", "add"),
            ("Subtract Constant", "subtract"),
            ("Multiply Constant", "multiply")
        ]
        
        self.operation_frame = tk.LabelFrame(self.root, text="Operations")
        self.operation_frame.pack(pady=10, fill=tk.X)
        
        for text, mode in operations:
            rb = tk.Radiobutton(
                self.operation_frame, 
                text=text, 
                variable=self.operation_var, 
                value=mode,
                command=self.update_parameter_control
            )
            rb.pack(side=tk.LEFT, padx=5)
        
        # Parameter control
        self.parameter_frame = tk.Frame(self.root)
        self.parameter_frame.pack(pady=10, fill=tk.X)
        
        self.param_label = tk.Label(self.parameter_frame, text="Key/Value:")
        self.param_label.pack(side=tk.LEFT, padx=5)
        
        self.param_entry = tk.Entry(self.parameter_frame)
        self.param_entry.pack(side=tk.LEFT, padx=5)
        self.param_entry.insert(0, "128")
        
        self.apply_btn = tk.Button(self.parameter_frame, text="Apply", command=self.apply_operation)
        self.apply_btn.pack(side=tk.LEFT, padx=5)
        
        # Progress bar
        self.progress = ttk.Progressbar(self.root, orient=tk.HORIZONTAL, mode='determinate')
        self.progress.pack(fill=tk.X, padx=10, pady=5)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        self.status_bar = tk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        self.status_bar.pack(fill=tk.X)
        
        self.update_parameter_control()
    
    def update_parameter_control(self):
        operation = self.operation_var.get()
        if operation in ["xor", "add", "subtract", "multiply"]:
            self.param_label.config(text="Key/Value:")
            self.param_entry.config(state=tk.NORMAL)
        elif operation == "shuffle":
            self.param_label.config(text="Seed:")
            self.param_entry.config(state=tk.NORMAL)
        else:  # invert
            self.param_label.config(text="(No parameter needed)")
            self.param_entry.config(state=tk.DISABLED)
    
    def load_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image files", "*.png;*.jpg;*.jpeg;*.bmp"), ("All files", "*.*")]
        )
        if file_path:
            try:
                self.original_image = Image.open(file_path)
                self.modified_image = self.original_image.copy()
                self.display_images()
                self.status_var.set(f"Loaded: {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load image: {str(e)}")
    
    def save_image(self):
        if self.modified_image is None:
            messagebox.showwarning("Warning", "No modified image to save")
            return
            
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg"), ("BMP", "*.bmp"), ("All files", "*.*")]
        )
        if file_path:
            try:
                self.modified_image.save(file_path)
                self.status_var.set(f"Saved: {file_path}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save image: {str(e)}")
    
    def display_images(self):
        if self.original_image:
            # Resize for display while maintaining aspect ratio
            display_size = (350, 350)
            
            # Original image
            original_display = self.original_image.copy()
            original_display.thumbnail(display_size, Image.LANCZOS)
            original_tk = ImageTk.PhotoImage(original_display)
            self.original_label.config(image=original_tk)
            self.original_label.image = original_tk
            
            # Modified image
            modified_display = self.modified_image.copy()
            modified_display.thumbnail(display_size, Image.LANCZOS)
            modified_tk = ImageTk.PhotoImage(modified_display)
            self.modified_label.config(image=modified_tk)
            self.modified_label.image = modified_tk
    
    def apply_operation(self):
        if self.original_image is None:
            messagebox.showwarning("Warning", "Please load an image first")
            return
            
        operation = self.operation_var.get()
        self.progress["value"] = 0
        self.root.update_idletasks()
        
        try:
            if operation == "xor":
                key = int(self.param_entry.get())
                self.xor_encrypt(key)
            elif operation == "shuffle":
                seed = self.param_entry.get()
                if not seed:
                    seed = "default_seed"
                self.shuffle_pixels(seed)
            elif operation == "invert":
                self.invert_colors()
            elif operation == "add":
                value = int(self.param_entry.get())
                self.add_value(value)
            elif operation == "subtract":
                value = int(self.param_entry.get())
                self.subtract_value(value)
            elif operation == "multiply":
                value = float(self.param_entry.get())
                self.multiply_value(value)
            
            self.display_images()
            self.progress["value"] = 100
            self.status_var.set(f"Applied {operation} operation")
        except Exception as e:
            messagebox.showerror("Error", f"Operation failed: {str(e)}")
            self.status_var.set("Operation failed")
    
    def xor_encrypt(self, key):
        """Apply XOR operation to each pixel component"""
        self.key = key
        img_array = np.array(self.original_image)
        
        # Process each pixel
        total_pixels = img_array.shape[0] * img_array.shape[1]
        processed = 0
        
        for i in range(img_array.shape[0]):
            for j in range(img_array.shape[1]):
                for k in range(img_array.shape[2]):
                    img_array[i, j, k] ^= key
                
                processed += 1
                if processed % 100 == 0:  # Update progress every 100 pixels
                    self.progress["value"] = (processed / total_pixels) * 100
                    self.root.update_idletasks()
        
        self.modified_image = Image.fromarray(img_array)
    
    def shuffle_pixels(self, seed):
        """Shuffle pixels using a seed for reproducibility"""
        random.seed(seed)
        img_array = np.array(self.original_image)
        flattened = img_array.reshape(-1, img_array.shape[-1])
        
        # Create shuffled indices
        indices = list(range(len(flattened)))
        random.shuffle(indices)
        
        # Apply shuffle
        shuffled = flattened[indices]
        shuffled_array = shuffled.reshape(img_array.shape)
        
        self.modified_image = Image.fromarray(shuffled_array)
        self.progress["value"] = 100
    
    def invert_colors(self):
        """Invert all colors"""
        img_array = 255 - np.array(self.original_image)
        self.modified_image = Image.fromarray(img_array)
        self.progress["value"] = 100
    
    def add_value(self, value):
        """Add a constant to each pixel component"""
        img_array = np.clip(np.array(self.original_image) + value, 0, 255).astype(np.uint8)
        self.modified_image = Image.fromarray(img_array)
        self.progress["value"] = 100
    
    def subtract_value(self, value):
        """Subtract a constant from each pixel component"""
        img_array = np.clip(np.array(self.original_image) - value, 0, 255).astype(np.uint8)
        self.modified_image = Image.fromarray(img_array)
        self.progress["value"] = 100
    
    def multiply_value(self, value):
        """Multiply each pixel component by a constant"""
        img_array = np.clip(np.array(self.original_image) * value, 0, 255).astype(np.uint8)
        self.modified_image = Image.fromarray(img_array)
        self.progress["value"] = 100

if __name__ == "__main__":
    root = tk.Tk()
    app = ImageEncryptorApp(root)
    root.mainloop()