# Member 5 – Quality Testing

## My role (simple English)

I am Member 5. I test the background-removal feature made by Rishi.

I give the program some JPG and PNG images. The program tries to remove each background. I record how long each image takes. Then I open every original image and its output and write what looks good or what needs improvement.

I do not change Rishi's background-removal code. The test script calls his real `remove_background()` function.

## Files in this ZIP

- `evaluate_images.py` – Runs the tests. It reads JPG/PNG images from a folder, calls Rishi's function, saves output PNGs, and creates `results.csv`. One failed image does not stop the other tests.
- `test_plan.md` – Gives five test cases and explains how to inspect the outputs.
- `MEMBER5_README.md` – This guide.

## Where to put the files

Extract this ZIP into a folder named `Member5_Quality_Testing` inside the root of Rishi's project.

The folders should look like this:

```text
Image-Background-Removal-System-main/
│
├── Background_removal/
│   ├── background_removal.py
│   ├── demo.py
│   └── requirements.txt
│
├── Member5_Quality_Testing/
│   ├── evaluate_images.py
│   ├── test_plan.md
│   └── MEMBER5_README.md
│
├── test_images/
└── test_outputs/
```

Important: `Member5_Quality_Testing` and `Background_removal` must be next to each other. Do not put the testing folder inside `Background_removal`.

## Windows PowerShell: exact commands

Open PowerShell. Change the first path below if your project is not in Downloads.

```powershell
cd "$HOME\Downloads\Image-Background-Removal-System-main"
```

Check your Python version. Rishi's README says to use Python 3.11, 3.12, or 3.13.

```powershell
python --version
```

Install Rishi's project requirements:

```powershell
python -m pip install -r .\Background_removal\requirements.txt
```

Create folders for your input images and outputs:

```powershell
New-Item -ItemType Directory -Force .\test_images
New-Item -ItemType Directory -Force .\test_outputs
```

Copy your JPG and PNG test images into `test_images`. To create the invalid-file test, this command makes a text file whose name ends in `.jpg`:

```powershell
Set-Content .\test_images\invalid.jpg "This is not a real image file."
```

Run the test script:

```powershell
python .\Member5_Quality_Testing\evaluate_images.py --input ".\test_images" --output ".\test_outputs"
```

The output PNG files and `results.csv` will be saved in `test_outputs`.

To run the same tests again after the model has been downloaded, save the second run in a different folder:

```powershell
python .\Member5_Quality_Testing\evaluate_images.py --input ".\test_images" --output ".\test_outputs_repeat"
```

## How to open the CSV

Open it in Excel with:

```powershell
Invoke-Item .\test_outputs\results.csv
```

If Excel is not installed, open it in Notepad:

```powershell
notepad .\test_outputs\results.csv
```

The CSV contains:
- `filename` – input image name
- `status` – SUCCESS or FAILURE
- `processing_time_seconds` – elapsed time in seconds
- `output_path` – expected PNG save path (the file exists only when status is SUCCESS)
- `error_message` – error details when a test fails
- `parts_of_subject_missing` – blank for my visual notes
- `unwanted_background_remaining` – blank for my visual notes
- `edge_quality` – blank for my visual notes

After opening each output PNG beside its original, fill in the last three columns with what you actually see. Save the CSV after editing.

## Important timing note

The first successful call may download and load the U²-Net model. Its recorded time can include that setup. Keep that time in the CSV and label it as the first call in your report. Run the batch again into `test_outputs_repeat` for repeat timings after the model is available. Rishi's current function does not report model setup and inference as separate measurements, so do not describe the first time as pure processing time.

## 30-second explanation for my mentor

"My role as Member 5 is quality testing. I tested the background-removal function written by Rishi using different JPG and PNG images. I recorded whether each image succeeded or failed and its processing time. I compared the original images with the output PNGs and checked for missing subject parts, leftover background, and edge quality. My best result was: **[write your actual finding]**. The main problem I observed was: **[write your actual finding]**. The first run took **[your recorded time]** and may include model downloading or loading. I have not assumed an accuracy percentage."

Fill in every bracket only after you run the tests and inspect the images.

## Checks actually performed when preparing this package

- Inspected the supplied ZIP and found Rishi's `Background_removal/background_removal.py`.
- Confirmed that the function is named `remove_background(input_path, output_path)`.
- Read Rishi's requirements and module README. They specify Pillow and `rembg[cpu]`, and say the first run may download the model.
- The test script is designed to call that exact function.

A real U²-Net image-processing run and visual quality review have **not** been performed while preparing this package. You must run it on your computer and inspect the outputs before reporting findings.
