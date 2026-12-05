# Member 4 — Solid Background Colour

## My role in the project

Our B.Tech project is **Image Background Removal System**. Rishi (Member 3) gives me the subject as a transparent PNG. My first-review task is to put that subject on a plain, solid colour such as white or light blue.

Custom background pictures are planned for a later semester. This version only supports solid colours.

## What each file does

- `background_customization.py` — reusable function `apply_solid_background(input_png, output_png, colour)`. It places the subject over a chosen colour and saves a new PNG.
- `demo_colour.py` — a small terminal program. It lets me demonstrate the feature without waiting for the main project interface.
- `MEMBER4_README.md` — these setup, usage, and demo instructions.

## Why does the input need transparency?

The background-removal step should make the removed area transparent. Transparency tells my code which pixels belong to the subject and which areas should show the new colour. If the input still has its old background, that old background will remain visible. Soft transparency around hair and object edges is also kept, so the result looks smoother.

## 1. Open the project folder in VS Code

Put all three files in the same folder. Open that folder in VS Code, then choose **Terminal → New Terminal**. The commands below are for Windows PowerShell.

## 2. Install Pillow

```powershell
py -m pip install Pillow
```

If `py` is not available on your computer, try:

```powershell
python -m pip install Pillow
```

## 3. Run the demo

Replace the sample input path with the actual location and filename of Rishi's transparent PNG. Keep the quotation marks around paths, especially if a folder name contains spaces.

```powershell
py "demo_colour.py" "C:\Users\Student\Pictures\Rishi subject.png" "C:\Users\Student\Pictures\Member4 white result.png" "white"
```

For a light-blue background:

```powershell
py "demo_colour.py" "C:\Users\Student\Pictures\Rishi subject.png" "C:\Users\Student\Pictures\Member4 blue result.png" "lightblue"
```

A hex colour also works:

```powershell
py "demo_colour.py" "C:\Users\Student\Pictures\Rishi subject.png" "C:\Users\Student\Pictures\Member4 custom result.png" "#ADD8E6"
```

The input and output paths must be different. The code refuses to overwrite the original input PNG. The output folder is created if it does not already exist.

## 4. Example call for Member 3 / later integration

After importing the function from the same folder, Member 3 (or the main project code) can call it like this:

```python
from background_customization import apply_solid_background

apply_solid_background(
    input_png=r"C:\Project\outputs\rishi_transparent.png",
    output_png=r"C:\Project\outputs\subject_on_white.png",
    colour="white"
)
```

The function returns the saved output path as a string. It does not change the input file.

## 5. Quick visual check

1. Open Rishi's transparent PNG and the new output PNG in Photos or another image viewer.
2. Check that the subject is the same size and in the same position.
3. Check that the empty area is now the selected colour.
4. Zoom in around hair and other fine edges. They should look smooth, not like a hard cut-out.
5. Confirm that Rishi's original transparent PNG is still present and unchanged.

Tip: A viewer may show transparency as a checkerboard. That is normal for the input PNG.

## 6. 30-second explanation for my mentor

"My role is Member 4, background colour customization. I take the transparent PNG produced by the background-removal module and place the subject over a solid colour selected by the user. I used Pillow's alpha compositing, which uses the PNG's transparency and keeps soft edges smooth. The function saves a separate output PNG, so the original transparent image is protected. For this first review I support solid colours; custom background images can be added in a later semester."

## Checks run while preparing this package

The package was tested with a small generated transparent PNG. The checks covered:

- importing the reusable function and running the terminal demo;
- confirming the output keeps the input image dimensions;
- checking that a transparent corner becomes the selected background colour;
- checking that a semi-transparent edge pixel is blended rather than discarded;
- confirming that the original input file remains unchanged; and
- confirming that using the same input and output path is rejected.

These are local test checks using a generated sample image. Please also run the demo with Rishi's actual PNG before the review.
