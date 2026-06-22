"""
Gesture Controller — Glove Mode Entry Point
============================================
CLI entry point for running the gesture-controlled virtual mouse
using HSV color-based glove detection.

Usage:
    python Gesture_Controller_Glove.py [--camera INDEX] [--calibrate] [--no-voice]
"""

import sys
import argparse

import cv2
import numpy as np

sys.path.insert(0, 'd:/guesture')
from protos import Config
from src.app import GestureApp
from src.glove_tracker import GloveTracker


def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Gesture Controlled Virtual Mouse — Glove Mode",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
How it works:
  Wear a colored glove (default: blue) and move your hand in front
  of the webcam. The system tracks the glove's position and moves
  the mouse cursor accordingly.

Options:
  --calibrate   Run color calibration before starting
  --trackbars   Show HSV trackbars for manual color tuning

Keyboard Controls:
  Q  →  Quit
  V  →  Toggle voice assistant
  P  →  Pause/resume gesture detection
        """,
    )

    parser.add_argument(
        "--camera", "-c",
        type=int,
        default=Config.CAMERA_INDEX,
        help=f"Camera index (default: {Config.CAMERA_INDEX})",
    )
    parser.add_argument(
        "--no-voice",
        action="store_true",
        help="Disable the voice assistant",
    )
    parser.add_argument(
        "--calibrate",
        action="store_true",
        help="Run interactive color calibration before starting",
    )
    parser.add_argument(
        "--trackbars",
        action="store_true",
        help="Show HSV trackbars for manual color tuning",
    )
    parser.add_argument(
        "--smoothing",
        type=int,
        default=Config.SMOOTHING_FACTOR,
        help=f"Cursor smoothing factor (default: {Config.SMOOTHING_FACTOR})",
    )

    return parser.parse_args()


def run_calibration(camera_index: int) -> tuple:
    """
    Interactive calibration: draw a rectangle around your glove
    and press SPACE to capture its color.

    Args:
        camera_index: Camera index to use.

    Returns:
        Tuple of (lower_hsv, upper_hsv) numpy arrays.
    """
    print("\n╔══════════════════════════════════════════╗")
    print("║         GLOVE COLOR CALIBRATION          ║")
    print("╠══════════════════════════════════════════╣")
    print("║  1. Place your glove inside the green    ║")
    print("║     rectangle on screen                  ║")
    print("║  2. Press SPACE to capture color         ║")
    print("║  3. Press Q to skip calibration          ║")
    print("╚══════════════════════════════════════════╝\n")

    cap = cv2.VideoCapture(camera_index)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, Config.FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, Config.FRAME_HEIGHT)

    tracker = GloveTracker()

    # Define ROI rectangle (center of frame)
    roi_w, roi_h = 200, 200
    frame_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    roi_x = (frame_w - roi_w) // 2
    roi_y = (frame_h - roi_h) // 2

    lower_hsv = None
    upper_hsv = None

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)

        # Draw ROI rectangle
        cv2.rectangle(
            frame,
            (roi_x, roi_y),
            (roi_x + roi_w, roi_y + roi_h),
            (0, 255, 0), 2,
        )

        # Instructions
        cv2.putText(
            frame, "Place glove inside rectangle",
            (roi_x - 50, roi_y - 20),
            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2,
        )
        cv2.putText(
            frame, "SPACE: Capture | Q: Skip",
            (roi_x - 30, roi_y + roi_h + 30),
            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1,
        )

        cv2.imshow("Glove Calibration", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord(" "):
            # Capture color from ROI
            lower_hsv, upper_hsv = tracker.calibrate(
                frame, (roi_x, roi_y, roi_w, roi_h)
            )
            print(f"  Calibrated HSV range:")
            print(f"    Lower: {lower_hsv}")
            print(f"    Upper: {upper_hsv}")
            break
        elif key == ord("q") or key == ord("Q"):
            print("  Calibration skipped. Using default color range.")
            break

    cap.release()
    cv2.destroyAllWindows()

    return lower_hsv, upper_hsv


def main():
    """Main entry point for glove mode gesture controller."""
    args = parse_args()

    # Apply CLI overrides
    Config.CAMERA_INDEX = args.camera
    Config.SMOOTHING_FACTOR = args.smoothing

    print(r"""
   ____           _                    ____            _             _ _
  / ___| ___  ___| |_ _   _ _ __ ___ / ___|___  _ __ | |_ _ __ ___ | | | ___ _ __
 | |  _ / _ \/ __| __| | | | '__/ _ \ |   / _ \| '_ \| __| '__/ _ \| | |/ _ \ '__|
 | |_| |  __/\__ \ |_| |_| | | |  __/ |__| (_) | | | | |_| | | (_) | | |  __/ |
  \____|\___||___/\__|\__,_|_|  \___|\____\___/|_| |_|\__|_|  \___/|_|_|\___|_|

                         ╔══════════════════════╗
                         ║   GLOVE TRACKING MODE ║
                         ╚══════════════════════╝
    """)

    # Run calibration if requested
    if args.calibrate:
        lower_hsv, upper_hsv = run_calibration(args.camera)
        if lower_hsv is not None:
            Config.GLOVE_HSV_LOWER = tuple(lower_hsv)
            Config.GLOVE_HSV_UPPER = tuple(upper_hsv)

    try:
        app = GestureApp(
            mode="glove",
            camera_index=args.camera,
            enable_voice=not args.no_voice,
        )

        # Enable trackbars if requested
        if args.trackbars and app.glove_tracker:
            app.glove_tracker.create_trackbar_window()

        app.run()
    except RuntimeError as e:
        print(f"\n[ERROR] {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
