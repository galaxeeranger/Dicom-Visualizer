# Dicom Visualizer

A lightweight GPU-accelerated 3D DICOM volume visualization tool built with Python, VTK, SimpleITK, and PyDicom.

Dicom Visualizer allows users to load a folder containing DICOM slices and interactively visualize the reconstructed 3D volume. The application automatically detects DICOM series, prepares volumetric data, and renders it using VTK volume rendering.

---

## Features

### DICOM Loading

* Load complete DICOM series from a folder
* Automatic DICOM series detection
* Supports:

  * CT Scans
  * MRI Scans
  * Other volumetric DICOM datasets

### Dual Loading Engine

* Primary Loader: SimpleITK
* Fallback Loader: PyDicom
* Automatic recovery if one loader fails

### Volume Processing

* Automatic volume normalization
* 2D, 3D, and 4D DICOM support
* Automatic volume preparation for rendering

### GPU Accelerated Rendering

* High-performance VTK GPU volume rendering
* Interactive rotation
* Zoom and pan support
* Real-time volume visualization

### User Interface

* Splash screen during loading
* Loading progress indicator
* Cancel loading operation
* Draggable splash window

### Standalone Executable

* Can be distributed as a single EXE using PyInstaller
* No Python installation required for end users

---

## Project Structure

```text
DicomVisualizer/
│
├── dcm_main.py           # Main application
├── download_image.py     # Downloads splash image
├── splash.png            # Splash screen image
├── icon.ico              # Application icon
├── requirements.txt      # Python dependencies
└── README.md
```

---

## Requirements

### Python Version

```text
Python 3.10+
```

### Main Dependencies

```text
vtk
SimpleITK
pydicom
numpy
Pillow
tkinter
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running from Source

### Option 1: Launch and Select Folder

```bash
python dcm_main.py
```

A folder selection dialog will open.

Select the DICOM directory containing the scan series.

### Option 2: Pass DICOM Folder Path

```bash
python dcm_main.py "D:\PatientData\CT_Scan"
```

The application will load the DICOM series directly.

---

## Building Splash Image

Download the splash image:

```bash
python download_image.py
```

This will create:

```text
splash.png
```

---

## Creating Standalone EXE

Install PyInstaller:

```bash
pip install pyinstaller
```

Build executable:

```bash
pyinstaller --onefile --windowed --name DicomVisualizer --icon=icon.ico --add-data "splash.png;." dcm_main.py
```

After build completes:

```text
dist/
└── DicomVisualizer.exe
```

Run:

```bash
DicomVisualizer.exe
```

or pass a DICOM folder:

```bash
DicomVisualizer.exe "D:\PatientData\CT_Scan"
```

---

## Supported Input Formats

### Folder Input

```text
Patient/
├── slice001.dcm
├── slice002.dcm
├── slice003.dcm
└── ...
```

### Single DICOM File

```text
scan.dcm
```

---

## Rendering Pipeline

```text
DICOM Series
      │
      ▼
SimpleITK Loader
      │
      ▼
PyDicom Fallback
      │
      ▼
Volume Preparation
      │
      ▼
NumPy Volume
      │
      ▼
VTK ImageData
      │
      ▼
GPU Volume Rendering
```

---

## Controls

### Mouse

| Action             | Operation     |
| ------------------ | ------------- |
| Left Click + Drag  | Rotate Volume |
| Mouse Wheel        | Zoom          |
| Right Click + Drag | Pan           |

---

## Use Cases

* Medical Imaging Visualization
* CT Scan Inspection
* MRI Scan Visualization
* Research and Development
* Medical Education
* Radiology Dataset Exploration
* DICOM Volume Validation

---

## Technologies Used

* Python
* VTK
* SimpleITK
* PyDicom
* NumPy
* Pillow
* Tkinter

---

## Future Enhancements

* Multi-planar Reconstruction (MPR)
* Slice Viewer
* Window/Level Controls
* Segmentation Overlay
* Organ Visualization
* DICOM Metadata Viewer
* STL Export
* OBJ Export
* Measurement Tools
* Annotation Tools

---

## Author

Shivmurat Gupta

Website:
https://shivmuratgupta.com

---

## License

This project is provided for educational, research, and visualization purposes.
