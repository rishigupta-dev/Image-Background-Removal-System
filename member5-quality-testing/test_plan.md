# Member 5 – Quality Testing Plan

## Goal

My job is to test Rishi's background-removal code, record the processing time, and inspect the saved images. I do not change Rishi's algorithm or invent an accuracy score.

The test runner imports and calls the real function:

`remove_background(input_path, output_path)`

from `Background_removal/background_removal.py`.

## Before testing

1. Put the `Member5_Quality_Testing` folder beside Rishi's `Background_removal` folder.
2. Make a folder named `test_images` in the project root.
3. Put JPG and PNG test images in `test_images`.
4. Make a folder named `test_outputs` in the project root, or let the script create it.
5. Install Rishi's requirements once, using the PowerShell commands in `MEMBER5_README.md`.
6. Run the test script. It saves one PNG per input image and a `results.csv` file in `test_outputs`.

The script records filename, success/failure, elapsed time in seconds, output path, and error message. The three visual-observation columns are left blank for me.

## Five practical test cases

| No. | Test case | What image to use | What to inspect |
|---|---|---|---|
| 1 | Simple product | One clearly separated object, such as a bottle, mug, or shoe, on a plain contrasting background | Is the whole product kept? Is the plain background removed? Are the edges clean? |
| 2 | Portrait with fine hair | A person's portrait with loose, curly, or flyaway hair | Are fine hair strands kept? Does the output cut off hair? Is the edge around the head natural? |
| 3 | Cluttered background | A subject in front of many objects, patterns, or furniture | Does any unwanted background remain? Are background objects accidentally kept? Is any part of the subject removed? |
| 4 | Subject similar in colour to background | For example, a light object on a light wall, or a dark object on a dark background | Can you still see the full subject? Are parts of the subject mistakenly removed with the background? |
| 5 | Invalid file | Create a text file but name it `invalid.jpg` and put it in `test_images` | Does the script report FAILURE and an error message, then continue testing the remaining images? There should be no valid output PNG for this file. |

Use images you are allowed to use. Do not use private or sensitive portraits without permission.

## How to compare each original and output

1. Open the original image from `test_images`.
2. Open its matching `*_background_removed.png` file from `test_outputs`.
3. View them side by side at a similar zoom level.
4. Check the complete outline of the subject: top, bottom, left, and right.
5. Look closely at difficult areas such as hair, thin parts, holes, transparent-looking areas, and object edges.
6. In the PNG, look at the transparent area around the subject. An image viewer may show transparency as a checkerboard or as a plain colour.
7. Fill in the three manual columns in `results.csv` using your own observations:
   - `parts_of_subject_missing`: write what part is missing, or `No visible missing part`.
   - `unwanted_background_remaining`: write what background is still visible, or `No visible leftover background`.
   - `edge_quality`: describe it as `Clean`, `Rough`, `Halo`, or explain what you actually see.

These are visual notes, not automatic measurements. Do not write a percentage or claim an image is accurate unless you have a defined measurement method and evidence.

## Processing-time note: first model run

Rishi's function creates a U²-Net session using `rembg`. On the first successful image, the model may need to download and load. That first recorded processing time can therefore include setup as well as image processing.

- Keep the first-call time in the CSV; do not hide or change it.
- In your report, label it as **first call (may include model download/loading)**.
- Treat later calls as repeat runs only if the model is already available locally.
- If you want to compare repeat processing fairly, run the same batch again after the model has been downloaded and loaded once. Keep the second run's CSV separately by choosing a different output folder, for example `test_outputs_repeat`.
- Do not call the first-call time “pure inference time”: Rishi's current function does not separately expose model setup time and inference time.

## What to report

For each image, report the status and the recorded seconds from the CSV. Then use your own side-by-side inspection notes to explain what looks good and what has visible problems. Report failures and errors honestly. Do not invent timings, observations, or accuracy percentages.
