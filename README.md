<div align="center">

# 🖼️ Pixel Manipulation — Image Encryption Tool

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Pillow](https://img.shields.io/badge/Library-Pillow-green?style=for-the-badge)
![NumPy](https://img.shields.io/badge/Library-NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

> A Python desktop application that encrypts and transforms images through direct pixel manipulation — featuring XOR encryption, pixel shuffling, color inversion, and mathematical operations, all with a side-by-side GUI comparison view.

</div>

---

## 📸 Overview

This tool manipulates images at the pixel level to demonstrate basic image encryption techniques. Using **Pillow** for image processing and **NumPy** for fast array operations, it provides a real-time before/after view of every transformation applied.

---

## ✨ Features

### 🖼️ Image Loading & Saving
- Open images in **PNG, JPEG, and BMP** formats
- Save modified images in any supported format
- Side-by-side **original vs. modified** comparison view

### 🔐 Pixel Operations

| Operation | Description | Parameter |
|---|---|---|
| **XOR Encryption** | XORs every pixel component with a numeric key | Key (integer) |
| **Pixel Shuffle** | Randomly shuffles all pixels using a seed | Seed (string/int) |
| **Invert Colors** | Flips all pixel values (`255 - value`) | None |
| **Add Constant** | Adds a value to every pixel component | Value (integer) |
| **Subtract Constant** | Subtracts a value from every pixel component | Value (integer) |
| **Multiply Constant** | Multiplies every pixel component by a factor | Value (float) |

### 🎛️ GUI Elements
- **Radio buttons** for operation selection
- **Parameter input** that updates label contextually per operation
- **Progress bar** for longer operations (e.g. XOR on large images)
- **Status bar** showing current file path and operation state

---

## 🚀 Getting Started

### Prerequisites
- Python 3.x
- Pillow
- NumPy

### Installation

```bash
# Clone the repository
git clone https://github.com/sekere01/pixel-manipulation-for-image-encryption.git

# Navigate into the directory
cd pixel-manipulation-for-image-encryption

# Install dependencies
pip install pillow numpy

# Run the application
python pixelmanipulation.py
```

---

## 📖 Usage

1. Click **Load Image** to open a PNG, JPEG, or BMP file
2. Select an **operation** from the radio buttons
3. Enter a **key, seed, or value** in the parameter field (if required)
4. Click **Apply** to process the image
5. Compare **original vs. modified** side by side
6. Click **Save Image** to export the result

---

## 🔐 How the Encryption Works

### XOR Encryption
XOR is reversible — applying the same key twice restores the original image:
```
encrypted_pixel = original_pixel XOR key
decrypted_pixel = encrypted_pixel XOR key  # Same operation
```

### Pixel Shuffle
Pixels are randomly reordered using a seeded random number generator. The same seed must be used to reverse the shuffle and restore the original:
```
random.seed(seed) → shuffle indices → reorder pixels
```

### Invert Colors
Each pixel component is subtracted from 255:
```
inverted = 255 - original
```

### Math Operations
All math operations use `numpy.clip` to clamp values within the valid `0–255` range, preventing overflow:
```python
np.clip(img_array + value, 0, 255).astype(np.uint8)
```

---

## 📁 Project Structure

```
pixel-manipulation-for-image-encryption/
│
├── pixelmanipulation.py   # Main application file
└── README.md              # Project documentation
```

---

## ⚠️ Disclaimer

> This tool is intended for **educational purposes only** to demonstrate basic image encryption concepts.
>
> XOR and pixel shuffling are **not cryptographically secure** and should not be used to protect sensitive data in real-world applications. For production-grade image security, use established cryptographic standards.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to open an issue or submit a pull request.
