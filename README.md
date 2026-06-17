# Dicom Visualizer

A powerful medical imaging visualization toolkit for CT and MRI datasets.

Dicom Visualizer provides two applications:

1. **Dicom Visualizer CLI** – Fast command-line DICOM volume rendering.
2. **Dicom Visualizer Desktop** – Drag-and-drop graphical viewer with splash screen and interactive loading.

The project enables radiologists, researchers, students, and developers to load DICOM studies, reconstruct 3D volumes, and visualize medical scans using GPU-accelerated rendering.

---

# Features

## DICOM Support

* Load complete DICOM studies
* CT Scan support
* MRI Scan support
* Single DICOM file support
* DICOM folder support
* Automatic series detection

## Smart Loading Pipeline

* SimpleITK primary loader
* PyDicom fallback loader
* Automatic error recovery
* Handles large medical datasets

## 3D Visualization

* GPU accelerated rendering
* Real-time volume rendering
* Interactive navigation
* High-performance VTK rendering

## Desktop GUI Version

* Drag-and-drop support
* Folder selection dialog
* Loading splash screen
* Progress indicator
* Cancel loading operation
* Draggable startup window

## CLI Version

* Lightweight
* Fast startup
* Suitable for scripting
* Command-line dataset loading

---

# What This Project Can Do

✅ Load CT scan DICOM studies

✅ Load MRI scan DICOM studies

✅ Automatically detect DICOM series

✅ Reconstruct 3D medical volumes

✅ Normalize voxel intensities

✅ Convert DICOM datasets into VTK volumes

✅ GPU-based volume rendering

✅ Interactive 3D exploration

✅ Run as standalone Windows executable

✅ Load datasets through GUI or command line

---

# Applications Included

## 1. Dicom Visualizer CLI

Command-line application for loading and rendering DICOM studies.

### Run

```bash
python dcm_main.py "D:\CT_SCAN"
```

or

```bash
DicomVisualizerCLI.exe "D:\MRI_SCAN"
```

### Best For

* Developers
* Researchers
* Automation pipelines
* Batch processing

---

## 2. Dicom Visualizer Desktop

Graphical drag-and-drop application.

### Features

* Select DICOM folder
* Drag and drop studies
* Loading progress window
* Splash screen
* Interactive volume viewer

### Run

```bash
python dcm_main.py
```

or

```bash
DicomVisualizer.exe
```

---

# Supported Data

## CT Scans

Examples:

* Chest CT
* Abdomen CT
* Brain CT
* Spine CT
* Lung CT

## MRI Scans

Examples:

* Brain MRI
* Knee MRI
* Spine MRI
* Shoulder MRI
* Cardiac MRI

---

# Download Sample Data

You can test the application using publicly available DICOM datasets from Kaggle.

Popular search terms:

* RSNA Intracranial Hemorrhage Detection
* Brain MRI Images for Brain Tumor Detection
* Medical Segmentation Decathlon
* CT Scan Dataset
* Chest CT Scan Dataset

Download datasets from:

[https://www.kaggle.com/datasets](https://www.kaggle.com/datasets)

After downloading:

```text
PatientStudy/
├── slice001.dcm
├── slice002.dcm
├── slice003.dcm
└── ...
```

Load the folder directly into Dicom Visualizer.

---

# Installation

## Create Virtual Environment

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

### Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

Recommended minimal requirements:

```text
numpy
vtk
SimpleITK
pydicom
Pillow
```

---

# Build Executables

## Install PyInstaller

```bash
pip install pyinstaller
```

---

## Build CLI Version

```bash
pyinstaller --onefile --name DicomVisualizerCLI dcm_main.py
```

Output:

```text
dist/
└── DicomVisualizerCLI.exe
```

---

## Build Desktop Version

```bash
pyinstaller --onefile --windowed --name DicomVisualizer --icon=icon.ico --add-data "splash.png;." dcm_main.py
```

Output:

```text
dist/
└── DicomVisualizer.exe
```

---

# Rendering Workflow

```text
DICOM Dataset
       │
       ▼
SimpleITK Loader
       │
       ▼
PyDicom Fallback
       │
       ▼
Volume Processing
       │
       ▼
NumPy Volume
       │
       ▼
VTK ImageData
       │
       ▼
GPU Volume Rendering
       │
       ▼
Interactive Viewer
```

---

# Mouse Controls

| Action           | Function      |
| ---------------- | ------------- |
| Left Mouse Drag  | Rotate Volume |
| Mouse Wheel      | Zoom          |
| Right Mouse Drag | Pan           |

---

# Technology Stack

* Python
* VTK
* SimpleITK
* PyDicom
* NumPy
* Pillow
* Tkinter
* PyInstaller

---

# Future Enhancements

* Multi-Planar Reconstruction (MPR)
* Axial View
* Coronal View
* Sagittal View
* DICOM Metadata Viewer
* Window/Level Controls
* Organ Segmentation
* Tumor Visualization
* STL Export
* OBJ Export
* Measurement Tools
* Annotation Tools
* AI-based Scan Analysis
* Radiology Report Generation

---

# Use Cases

* Radiology Education
* Medical Research
* DICOM Dataset Validation
* Medical Imaging Development
* CT Scan Visualization
* MRI Scan Visualization
* AI Medical Imaging Pipelines

---

# Author

Shivmurat Gupta

Website:
[https://shivmuratgupta.com](https://shivmuratgupta.com/)

LinkedIn:
[https://www.linkedin.com/in/shivmuratgupta](https://www.linkedin.com/in/shivmuratgupta)

---

# License

MIT License

Copyright (c) 2026 Shivmurat Gupta

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files to deal in the Software without restriction.
