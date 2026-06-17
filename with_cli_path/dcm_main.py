import os
import sys
import numpy as np
import pydicom
import vtk
import SimpleITK as sitk
from vtk.util import numpy_support

# Set DICOM input path
if len(sys.argv) < 2:
    print("Usage: python dcm_main.py <dicom_folder_path>")
    sys.exit(1)

input_path = sys.argv[1]

# Try loading DICOM with SimpleITK
def load_with_sitk(path):
    try:
        if os.path.isdir(path):
            reader = sitk.ImageSeriesReader()
            series_IDs = reader.GetGDCMSeriesIDs(path)
            if not series_IDs:
                raise ValueError("No DICOM series found.")
            series_file_names = reader.GetGDCMSeriesFileNames(path, series_IDs[0])
            reader.SetFileNames(series_file_names)
        else:
            reader = sitk.ImageFileReader()
            reader.SetFileName(path)

        image = reader.Execute()
        array = sitk.GetArrayFromImage(image)
        print("Loaded with SimpleITK. Shape:", array.shape)
        return array
    except Exception as e:
        print("SimpleITK failed:", e)
        return None

# Try loading with pydicom
def load_with_pydicom(path):
    try:
        if os.path.isdir(path):
            files = [os.path.join(path, f) for f in os.listdir(path) if f.endswith('.dcm')]
            slices = []
            for f in sorted(files):
                ds = pydicom.dcmread(f, force=True)
                if hasattr(ds, 'pixel_array'):
                    slices.append(ds.pixel_array)
            if not slices:
                raise ValueError("No readable DICOM slices found.")
            array = np.stack(slices, axis=0)
        else:
            ds = pydicom.dcmread(path, force=True)
            if not hasattr(ds, 'pixel_array'):
                raise ValueError("No pixel data found.")
            array = ds.pixel_array[np.newaxis, ...]
        print("Loaded with pydicom. Shape:", array.shape)
        return array
    except Exception as e:
        print("pydicom failed:", e)
        return None

# Normalize and prepare array for VTK
def prepare_volume(volume):
    if len(volume.shape) == 4:
        volume = volume[0]  # Take first timepoint if 4D
    elif len(volume.shape) == 2:
        volume = volume[np.newaxis, ...]  # Convert 2D to 3D
    elif len(volume.shape) != 3:
        raise ValueError("Unsupported volume shape: {}".format(volume.shape))

    volume = (volume - np.min(volume)) / (np.max(volume) - np.min(volume))
    volume = np.transpose(volume, (2, 1, 0))
    return volume.astype(np.float32)

# Convert to VTK ImageData
def vtk_from_numpy(volume):
    vtk_array = numpy_support.numpy_to_vtk(volume.ravel(order='F'), deep=True, array_type=vtk.VTK_FLOAT)
    image_data = vtk.vtkImageData()
    image_data.SetDimensions(volume.shape)
    image_data.GetPointData().SetScalars(vtk_array)
    return image_data

# Volume rendering
def render_volume(image_data):
    mapper = vtk.vtkGPUVolumeRayCastMapper()
    mapper.SetInputData(image_data)

    color = vtk.vtkColorTransferFunction()
    color.AddRGBPoint(0.0, 0.0, 0.0, 0.0)
    color.AddRGBPoint(1.0, 1.0, 1.0, 1.0)

    opacity = vtk.vtkPiecewiseFunction()
    opacity.AddPoint(0.0, 0.0)
    opacity.AddPoint(1.0, 0.2)

    volume_property = vtk.vtkVolumeProperty()
    volume_property.SetColor(color)
    volume_property.SetScalarOpacity(opacity)
    volume_property.ShadeOn()
    volume_property.SetInterpolationTypeToLinear()

    actor = vtk.vtkVolume()
    actor.SetMapper(mapper)
    actor.SetProperty(volume_property)

    renderer = vtk.vtkRenderer()
    renderer.AddVolume(actor)
    renderer.SetBackground(0.1, 0.1, 0.1)

    render_window = vtk.vtkRenderWindow()
    render_window.AddRenderer(renderer)
    render_window.SetSize(1200, 800)

    interactor = vtk.vtkRenderWindowInteractor()
    interactor.SetRenderWindow(render_window)

    render_window.Render()
    interactor.Start()

# --- MAIN EXECUTION ---
print("Trying to load with SimpleITK...")
volume = load_with_sitk(input_path)

if volume is None:
    print("Trying pydicom fallback...")
    volume = load_with_pydicom(input_path)

if volume is None:
    raise ValueError("Failed to load DICOM volume.")
 
volume = prepare_volume(volume)
image_data = vtk_from_numpy(volume)
render_volume(image_data)
