# Image background-removal integration

## My contribution

My contribution is connecting the image upload screen to the existing background-removal function. My Streamlit app lets the user upload an image, click **Remove Background**, view the transparent PNG, and download it.

I do not rewrite or train the background-removal model. My app calls the existing `remove_background(input_path, output_path)` function.

## What I inspected

I inspected the supplied project ZIP and found the real processing module here:

`Background_removal/background_removal.py`

The function is:

```python
remove_background(input_path, output_path)
```

It accepts two filesystem paths. It checks that the input file exists, accepts `.jpg`, `.jpeg`, `.png`, `.webp`, and `.bmp`, requires the output extension to be `.png`, opens and corrects the image orientation, runs the pretrained U²-Net model through `rembg`, saves the result, and returns the output `Path`.

The existing module dependencies are Pillow and `rembg[cpu]`. My Streamlit integration also needs Streamlit. The `requirements.txt` in this ZIP combines those requirements.

## Files in this ZIP

- `app.py` – my Streamlit integration. It calls the upload screen, saves uploaded bytes to a temporary input file, calls the existing processing function, reads the output PNG before temporary files are cleaned up, keeps the result in Streamlit session state, previews it, and provides a download button.
- `MEMBER3_README.md` – these setup, integration, and testing instructions.
- `requirements.txt` – the packages needed by the assembled app.

## Where I put the files after extraction

Extract this ZIP into the main project folder that contains the upload module and the background-removal folder. Put `app.py` and `requirements.txt` in that main folder. Keep the other modules in their existing locations.

The final folder should look like this:

```text
Image-Background-Removal-System/
│
├── app.py
├── upload_ui.py
├── requirements.txt
│
└── Background_removal/
    ├── background_removal.py
    ├── demo.py
    ├── CONTRIBUTION.md
    ├── README.md
    ├── input.jpg
    └── output.png
```

`upload_ui.py` comes from the upload-screen module. The `Background_removal` folder comes from the existing background-removal project. My ZIP contains only `app.py`, `MEMBER3_README.md`, and `requirements.txt`.

## Install and run on Windows PowerShell

I use Python 3.11 for this setup. Open the assembled main project folder in VS Code, choose **Terminal → New Terminal**, and run:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks virtual-environment activation, run this command once in the same terminal and activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Streamlit should open the app in a browser. If it does not, open the local URL printed in the terminal, usually `http://localhost:8501`.

## How my app works

1. I call `render_upload()` to show the upload screen and get its Streamlit uploaded file.
2. I read the complete uploaded content with `uploaded_file.getvalue()`.
3. When the user clicks **Remove Background**, I create a temporary folder.
4. I save the uploaded bytes as a temporary input image, keeping its JPG, JPEG, or PNG extension.
5. I pass the temporary input path and a temporary output PNG path to `remove_background()`.
6. I read the output PNG bytes before the temporary folder is deleted.
7. I store the PNG bytes in Streamlit session state. This keeps the result available during normal Streamlit reruns.
8. If a different image is selected, I clear the previous result.
9. I display the processed PNG and provide **Download PNG**.

## End-to-end test

1. Start the app with `streamlit run app.py`.
2. Select a valid JPG or PNG image in the upload screen.
3. Confirm that the original-image preview appears.
4. Click **Remove Background** and wait for processing to finish. The first run may take longer because the pretrained model may need to download.
5. Confirm that the background-removed PNG appears.
6. Click **Download PNG**.
7. Open the downloaded PNG from the Downloads folder and confirm that it opens and that the background is transparent (for example, view it in an editor that displays transparency).

Then select a different image. The old processed result should disappear until the new image is processed.

## 30-second explanation for my mentor

“My contribution is the Streamlit integration. I connect the image upload screen to the existing background-removal function. When the user selects an image and clicks Remove Background, I save the uploaded bytes to a temporary file and pass its path to the processing function. I read the generated PNG before cleaning up the temporary files, keep the result available across Streamlit reruns, show the result, and provide a Download PNG button. I also clear the old result when a different image is selected.”

## Checks I ran and checks for the project laptop

I inspected both supplied ZIP files. I confirmed that the upload module defines `render_upload()` and returns the uploaded file, and I inspected the actual background-removal source and its requirements. I also checked that the integration code compiles, that the ZIP opens without errors, and that it contains only the three files I own.

I have not run the complete Streamlit app with the actual model in this environment. The assembled-project checks still need to be run on our laptop: install the combined requirements, start Streamlit, upload a real image, process it with the pretrained model, download the PNG, open the downloaded file, and confirm its transparency. The first model run may download model data and take extra time.
