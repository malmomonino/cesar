# Beta Blocker Prototype

Real-time face detection and blur privacy tool for screen capture censoring.

## Features

- **Real-time Face Detection**: Detects faces in screen capture using Haar Cascade
- **Multiple Censoring Options**:
  - Gaussian blur (default)
  - Black bar overlay
  - Pixelation effect
- **Live Preview**: View censored screen in real-time
- **FPS Counter**: Monitor performance

## Requirements

- Python 3.8+
- Windows, macOS, or Linux

## Installation

### Option 1: Install from PyPI (Coming Soon)
```bash
pip install beta-blocker
```

### Option 2: Install from GitHub
```bash
git clone https://github.com/malmomonino/cesar.git
cd cesar
pip install -e .
```

### Option 3: Manual Installation
```bash
git clone https://github.com/malmomonino/cesar.git
cd cesar
pip install -r requirements.txt
```

## Usage

### Command Line (if installed as package)
```bash
beta-blocker
```

### Direct Python Script
```bash
python beta_blocker.py
```

## Controls

- **Q** - Quit the application
- The application will display a live preview window with detected faces blurred

## Configuration

Edit `beta_blocker.py` to customize:

- **Monitor Selection**: Change `sct.monitors[1]` to select different monitors
- **Blur Intensity**: Adjust `intensity=35` parameter (higher = more blur)
- **Face Detection Sensitivity**: Modify `scaleFactor=1.1` and `minNeighbors=5`
- **Minimum Face Size**: Adjust `minSize=(30, 30)` to filter small/large faces

## Censoring Options

The script includes three censoring methods (uncomment to use):

1. **Blur** (default) - Gaussian blur effect
2. **Black Bar** - Solid black rectangle
3. **Pixelate** - Pixelated/mosaic effect

## Dependencies

- **opencv-python**: Computer vision and face detection
- **mss**: Fast screenshot capture
- **numpy**: Array/image processing
- **Pillow**: Image manipulation

## License

MIT License

## Contributing

Pull requests are welcome! Feel free to submit issues and enhancement requests.

## Disclaimer

This tool is intended for privacy protection and legitimate use cases. Ensure you have proper permissions before capturing and processing screen content.
