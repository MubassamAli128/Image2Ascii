# Image2ASCII Converter

A lightweight Python script that converts an image into a high-contrast, colorized ASCII-art PNG using [Pillow](https://python-pillow.org/).

## Results

| Original Image (`photo.png`) | ASCII Output (`color_ascii.png`) |
| :---: | :---: |
| ![Original Input Image](photo.png) | ![Color ASCII Art Output](color_ascii.png) |

## How It Works

The converter in [`file.py`](file.py) processes the input image in six steps:

1. **Load & Convert to RGB**: Opens `photo.png` and normalizes it to `RGB` mode.
2. **Aspect-Ratio-Aware Resizing**: Scales the image to a fixed grid width of `135` characters and computes the grid height using the `8/14` character cell aspect ratio (`int(img.height / img.width * w * 8 / 14)`) so the rendered text preserves the original proportions.
3. **Brightness Enhancement**: Boosts image brightness by a factor of `1.8` via `ImageEnhance.Brightness` to bring out detail in darker regions.
4. **Luminance-to-Character Mapping**: Converts the resized image to 8-bit grayscale (`"L"`) and maps each pixel's intensity (`0–255`) onto the 10-level ASCII density ramp:
   ```text
   .:-=+*#%@
   ```
5. **Colorized Text Rendering**: Creates a black `RGB` canvas of size `(w * 8, h * 14)` and draws each mapped ASCII character at `(x * 8, y * 14)` using `consolab.ttf` (Consolas Bold, `14pt`) colored with the corresponding enhanced `RGB` pixel value.
6. **Export**: Saves the rendered image to `color_ascii.png` and prints the output filename, pixel dimensions, and total character count to stdout.

## Prerequisites

- **Python 3.8+**
- **Pillow** (listed in [`requirements.txt`](requirements.txt))
- **Consolas Bold font (`consolab.ttf`)**: Included by default on Windows (`C:\Windows\Fonts\consolab.ttf`). On macOS or Linux, install Consolas or update line 12 of [`file.py`](file.py) to point to another monospace `.ttf` font (e.g., `DejaVuSansMono-Bold.ttf`).

## Installation

1. **Clone or download** this project directory and open a terminal inside it:
   ```bash
   cd path/to/test
   ```

2. **(Optional) Create and activate a virtual environment**:
   - **Windows (PowerShell)**:
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
   - **macOS / Linux**:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Place your input image in the project root as `photo.png` and run:

```bash
python file.py
```

The script generates `color_ascii.png` in the same directory and prints a summary, for example:

```text
color_ascii.png (1080, 1078) 10395 characters
```

## Configuration

You can customize the output by editing the constants in [`file.py`](file.py):

| Parameter | Default | Description |
| :--- | :--- | :--- |
| `CHARS` | `".:-=+*#%@"` | Character ramp ordered from darkest to brightest |
| Input path | `"photo.png"` | Source image file path |
| `w` | `135` | Output width in ASCII characters |
| Brightness factor | `1.8` | Multiplier passed to `ImageEnhance.Brightness` |
| Font & size | `"consolab.ttf"`, `14` | Monospace TrueType font used to draw characters |
| Cell size | `8 × 14` px | Pixel spacing per character on the output canvas |
| Output path | `"color_ascii.png"` | Generated ASCII-art image file path |

## Project Structure

```text
.
├── file.py            # Main image-to-ASCII converter script
├── photo.png          # Sample input image
├── color_ascii.png    # Generated color ASCII-art output
├── requirements.txt   # Python dependencies
└── README.md          # Project documentation
```
