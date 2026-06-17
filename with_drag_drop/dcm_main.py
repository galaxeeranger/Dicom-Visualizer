import os
import sys
import numpy as np
import pydicom
import vtk
import SimpleITK as sitk
from vtk.util import numpy_support
import threading
import tkinter as tk
from PIL import Image, ImageTk
import time


# Set DICOM input path
if len(sys.argv) < 2:
    import tkinter.filedialog as fd
    input_path = fd.askdirectory(title="Select DICOM Folder")
    if not input_path:
        print("No input provided.")
        sys.exit(1)
else:
    input_path = sys.argv[1]
    
#------------->drag_drop_start
def show_splash_and_load():
    import tkinter.ttk as ttk
    from tkinter import messagebox

    splash = tk.Tk()
    splash.overrideredirect(True)
    splash.geometry("500x300+700+300")
    splash.configure(bg="black")

    # Allow window drag
    def start_move(event):
        splash.x = event.x
        splash.y = event.y

    def do_move(event):
        x = event.x_root - splash.x
        y = event.y_root - splash.y
        splash.geometry(f"+{x}+{y}")

    splash.bind("<Button-1>", start_move)
    splash.bind("<B1-Motion>", do_move)

    # Splash image or fallback
    try:
        img = Image.open("splash.png")
        splash_img = ImageTk.PhotoImage(img)
        panel = tk.Label(splash, image=splash_img, bg="black")
        panel.image = splash_img
        panel.pack()
    except:
        panel = tk.Label(splash, text="Loading DICOM Visualizer...", fg="white", bg="black", font=("Arial", 20))
        panel.pack(expand=True)

    # Status label
    progress_label = tk.Label(splash, text="Initializing...", fg="white", bg="black", font=("Arial", 12))
    progress_label.pack(pady=(10, 0))

    # Progress bar
    progress = ttk.Progressbar(splash, orient="horizontal", length=300, mode="determinate")
    progress.pack(pady=10)
    progress["maximum"] = 100

    # Cancel button
    cancel_flag = {"stop": False}

    def cancel():
        cancel_flag["stop"] = True
        splash.destroy()
        sys.exit("User canceled loading.")

    cancel_btn = tk.Button(splash, text="Cancel", command=cancel, bg="red", fg="white")
    cancel_btn.pack(pady=10)

    def update_status(msg, percent=None):
        progress_label.config(text=msg)
        if percent is not None:
            progress["value"] = percent
        splash.update_idletasks()

    def load_and_close():
        nonlocal splash
        try:
            update_status("Loading DICOM with SimpleITK...", 10)
            volume = load_with_sitk(input_path)
            if cancel_flag["stop"]: return

            if volume is None:
                update_status("Falling back to pydicom...", 30)
                volume = load_with_pydicom(input_path)
                if cancel_flag["stop"]: return

            if volume is None:
                update_status("❌ Failed to load DICOM", 100)
                time.sleep(1)
                splash.destroy()
                messagebox.showerror("Error", "Failed to load DICOM volume.")
                return

            update_status("Preparing volume...", 60)
            volume = prepare_volume(volume)
            if cancel_flag["stop"]: return

            update_status("Converting to VTK...", 80)
            image_data = vtk_from_numpy(volume)
            if cancel_flag["stop"]: return

            update_status("Launching viewer...", 100)
            time.sleep(1)
            splash.destroy()
            render_volume(image_data)

        except Exception as e:
            import traceback
            print("Error during loading:", traceback.format_exc())
            splash.destroy()
            messagebox.showerror("Error", str(e))

    threading.Thread(target=load_and_close, daemon=True).start()
    splash.mainloop()

#------------->drag_drop_end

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
if __name__ == "__main__":
    show_splash_and_load()
# show_splash()
# print("Trying to load with SimpleITK...")
# volume = load_with_sitk(input_path)

# if volume is None:
#     print("Trying pydicom fallback...")
#     volume = load_with_pydicom(input_path)

# if volume is None:
#     raise ValueError("Failed to load DICOM volume.")
 
# volume = prepare_volume(volume)
# image_data = vtk_from_numpy(volume)
# render_volume(image_data)
