# Hand-Writing Recognition

A Vietnamese handwriting recognition project using Tesseract OCR.

## Description

This application uses the Tesseract OCR library to recognize text from handwritten or printed Vietnamese text images. The program reads image files, processes them, extracts text, and saves the results to a text file.

## System Requirements

- Python 3.x
- OpenCV (cv2)
- PyTesseract
- Tesseract OCR engine with Vietnamese language pack

## Installation

### 1. Install Tesseract OCR

**Ubuntu/Debian:**
```bash
sudo apt update
sudo apt install tesseract-ocr
```

**Windows:**
Download and install from [GitHub Tesseract](https://github.com/UB-Mannheim/tesseract/wiki)

**macOS:**
```bash
brew install tesseract
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install pytesseract opencv-python
```

## Project Structure

```
lab3/
├── main.py                    # Main application file
├── data/
│   └── image.png             # Input image file
├── trained/
│   └── vie.traineddata       # Vietnamese training data
├── output.txt                # Output text file
├── requirements.txt          # Python dependencies
├── run.sh                    # Shell script to run the application
└── README.md                 # This documentation
```

## Usage

### Method 1: Using Python directly

1. Place the image file to be recognized in the `data/` directory with the name `image.png`

2. Run the program:
```bash
python3 main.py
```

### Method 2: Using the shell script

1. Make the script executable:
```bash
chmod +x run.sh
```

2. Run the script:
```bash
./run.sh
```

3. Results will be:
   - Displayed in the console
   - Saved to `output.txt` file with UTF-8 encoding

## Configuration

The program uses the following configurations:

- **TESSDATA_PREFIX**: Path to Tesseract data directory (`/usr/share/tesseract-ocr/4.00/tessdata`)
- **Language**: Vietnamese (`vie`)
- **Image processing**: Converts images to grayscale for better accuracy

## Files Description

### main.py
The main Python script that:
- Sets up Tesseract environment variables
- Loads and processes the input image
- Performs OCR recognition
- Saves results to output file

### requirements.txt
Lists all Python dependencies:
- `pytesseract`: Python wrapper for Tesseract OCR
- `tesseract-ocr`: Tesseract OCR engine

### run.sh
Shell script that:
- Sets up environment variables
- Executes the main Python script
- Can be used for automated deployment

## Features

- ✅ Vietnamese text recognition
- ✅ Grayscale image processing
- ✅ UTF-8 encoded text output
- ✅ Support for both handwritten and printed text
- ✅ Environment configuration management
- ✅ Automated execution script

## Best Practices

- Use high-resolution, clear images for better accuracy
- Ensure images have white background and black text
- Place text horizontally for optimal recognition
- Avoid complex backgrounds or noise in images

## Troubleshooting

### Error: "TesseractNotFoundError"
Ensure Tesseract is installed and added to your system PATH.

### Error: "lang 'vie' not found"
Install Vietnamese language pack:
```bash
sudo apt install tesseract-ocr-vie
```

### Poor recognition accuracy
- Check input image quality
- Try image preprocessing (noise reduction, contrast adjustment)
- Ensure text size is appropriate
- Verify image orientation is correct

### Permission denied on run.sh
Make the script executable:
```bash
chmod +x run.sh
```

## Environment Variables

The application uses the following environment variables:

- `TESSDATA_PREFIX`: Specifies the path to Tesseract training data
- Can be set in `main.py` or through `run.sh`

## Development

To contribute or modify this project:

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Make your changes
4. Test with sample images
5. Update documentation as needed

## Author

Developed for DAT301m - Lab 3 course project.

## License

This project is for educational purposes only.
