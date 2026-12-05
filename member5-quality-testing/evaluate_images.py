#!/usr/bin/env python3
r"""
Batch quality-testing runner for Rishi's Image Background Removal System.

Run from the project root:
python .\Member5_Quality_Testing\evaluate_images.py --input .\test_images --output .\test_outputs
"""

import argparse
import csv
import sys
import time
from pathlib import Path

# Locate and import Rishi's real processing function from the supplied project.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RISHI_MODULE_DIR = PROJECT_ROOT / "Background_removal"

if not RISHI_MODULE_DIR.is_dir():
    raise SystemExit(
        "Could not find Rishi's code folder: "
        f"{RISHI_MODULE_DIR}\n"
        "Put Member5_Quality_Testing beside the Background_removal folder."
    )

sys.path.insert(0, str(RISHI_MODULE_DIR))
try:
    from background_removal import remove_background
except ImportError as exc:
    raise SystemExit(
        "Could not import Rishi's remove_background function. "
        "Install the project's requirements first:\n"
        "python -m pip install -r .\\Background_removal\\requirements.txt\n"
        f"Import detail: {exc}"
    ) from exc


CSV_COLUMNS = [
    "filename",
    "status",
    "processing_time_seconds",
    "output_path",
    "error_message",
    "parts_of_subject_missing",
    "unwanted_background_remaining",
    "edge_quality",
]
SUPPORTED_INPUT_EXTENSIONS = {".jpg", ".jpeg", ".png"}


def get_arguments():
    parser = argparse.ArgumentParser(
        description="Test JPG and PNG images using Rishi's background-removal function."
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Folder containing the JPG/PNG images you want to test.",
    )
    parser.add_argument(
        "--output",
        required=True,
        help="Folder where processed PNG files and results.csv will be saved.",
    )
    return parser.parse_args()


def main():
    args = get_arguments()
    input_dir = Path(args.input).expanduser().resolve()
    output_dir = Path(args.output).expanduser().resolve()

    if not input_dir.is_dir():
        raise SystemExit(f"Input folder does not exist: {input_dir}")

    output_dir.mkdir(parents=True, exist_ok=True)

    image_files = sorted(
        path for path in input_dir.iterdir()
        if path.is_file() and path.suffix.lower() in SUPPORTED_INPUT_EXTENSIONS
    )

    if not image_files:
        print("No JPG or PNG files were found. An empty results CSV will be created.")

    results = []

    for image_path in image_files:
        output_path = output_dir / f"{image_path.stem}_background_removed.png"
        start_time = time.perf_counter()
        status = "SUCCESS"
        error_message = ""

        try:
            # This is Rishi's original function; no replacement algorithm is used.
            remove_background(image_path, output_path)
        except Exception as exc:
            status = "FAILURE"
            error_message = f"{type(exc).__name__}: {exc}"
            # Do not leave a partial output that could be mistaken for a valid result.
            try:
                if output_path.exists():
                    output_path.unlink()
            except OSError:
                pass

        elapsed = time.perf_counter() - start_time

        results.append({
            "filename": image_path.name,
            "status": status,
            "processing_time_seconds": f"{elapsed:.4f}",
            "output_path": str(output_path),
            "error_message": error_message,
            # These three fields are intentionally blank for your visual inspection.
            "parts_of_subject_missing": "",
            "unwanted_background_remaining": "",
            "edge_quality": "",
        })

        print(f"{image_path.name}: {status} ({elapsed:.4f} seconds)")
        if error_message:
            print(f"  Error: {error_message}")

    csv_path = output_dir / "results.csv"
    with csv_path.open("w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=CSV_COLUMNS)
        writer.writeheader()
        writer.writerows(results)

    print(f"\nFinished. Results CSV: {csv_path}")
    print("The script continues to the next image after an individual image fails.")
    print(
        "Timing note: the first successful call may include U2-Net model "
        "download/loading. Record that separately in your report; do not treat "
        "the first-call time as a normal repeat-processing time."
    )


if __name__ == "__main__":
    main()
