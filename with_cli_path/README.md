# Dicom Visualizer CLI

A lightweight, GPU-accelerated DICOM volume rendering application built with Python, VTK, SimpleITK, and PyDicom.

Dicom Visualizer allows users to load DICOM studies (CT, MRI, and other volumetric scans), reconstruct them into a 3D volume, and interactively explore the data using high-performance VTK rendering.

---

## Features

### DICOM Loading

* Load complete DICOM series from a folder
* Automatic DICOM series detection
* Supports single DICOM files and DICOM folders
* Handles CT, MRI, and volumetric medical datasets

### Intelligent Loading Engine

* Primary loader using SimpleITK
* Automatic fallback to PyDicom
* Robust error handling for unsupported datasets

### Volume Processing

* Automatic normalization of voxel intensities
* Supports:
  * 2D DICOM images
  * 3D volumes
  * 4D datasets (uses first timepoint)

### GPU Accelerated Rendering

* Real-time volume rendering using VTK GPU Ray Casting
* Smooth interaction with large datasets
* Interactive 3D visualization

### Interactive Controls

* Rotate volume
* Zoom in/out
* Pan view
* Explore anatomy from any angle

---

## What This Project Can Do

✅ Load DICOM studies from folders

✅ Read CT and MRI scans

✅ Automatically reconstruct volumetric data

✅ Normalize image intensities

✅ Convert NumPy volumes into VTK image data

✅ Render medical scans in 3D

✅ Utilize GPU acceleration for high performance

✅ Support both SimpleITK and PyDicom workflows

✅ Package into a standalone Windows executable

---

## Project Structure

```text
DicomVisualizer/
│
├── dcm_main.py
├── requirements.txt
├── README.md
├── icon.ico
└── dist/
```

---

## Requirements

### Python Version

```bash
Python 3.10+
```

### Required Libraries

```bash
numpy
vtk
SimpleITK
pydicom
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Application

### Option 1: Run from Source

Pass a DICOM folder path:

```bash
python dcm_main.py "D:\DICOM\Patient01"
```

Example:

```bash
python dcm_main.py "C:\Scans\CT_Study"
```

---

## Input Formats

### DICOM Folder

```text
PatientStudy/
├── IMG0001.dcm
├── IMG0002.dcm
├── IMG0003.dcm
└── ...
```

### Single DICOM File

```text
scan.dcm
```

---

## Rendering Workflow

```text
DICOM Files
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
NumPy Array
      │
      ▼
VTK ImageData
      │
      ▼
GPU Volume Rendering
```

---

## Mouse Controls

| Action           | Function      |
| ---------------- | ------------- |
| Left Mouse Drag  | Rotate Volume |
| Mouse Wheel      | Zoom          |
| Right Mouse Drag | Pan           |

---

## Building Standalone EXE

### Install PyInstaller

```bash
pip install pyinstaller
```

### Create Executable

```bash
pyinstaller --onefile --windowed --name "Dicom Visualizer" dcm_main.py
```

Generated executable:

```text
dist/
└── Dicom Visualizer.exe
```

Run:

```bash
Dicom Visualizer.exe "D:\DICOM\Patient01"
```

---

## Build Using Spec File

If using the provided spec file:

```bash
pyinstaller dcm_main.spec
```

Output executable will be created inside:

```text
dist/
```

---

## Example Usage

### Load CT Scan

```bash
Dicom Visualizer.exe "D:\CT_Scan"
```

### Load MRI Scan

```bash
Dicom Visualizer.exe "D:\MRI_Scan"
```

The application automatically:

1. Detects the DICOM series
2. Loads image slices
3. Reconstructs the volume
4. Converts to VTK format
5. Displays a 3D rendered view

---

## Technologies Used

* Python
* VTK
* SimpleITK
* PyDicom
* NumPy

---

## Future Enhancements

* Multi-Planar Reconstruction (MPR)
* Axial / Coronal / Sagittal Views
* Window / Level Controls
* DICOM Metadata Viewer
* Segmentation Overlay
* Organ Visualization
* STL Export
* Surface Reconstruction
* Measurement Tools
* Annotation Tools

---

## Author

Shivmurat Gupta

Website:
[https://shivmuratgupta.com](https://shivmuratgupta.com/)

---

## License

This project is intended for educational, research, and medical visualization purposes.
