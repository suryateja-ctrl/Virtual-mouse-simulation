"""
Gesture Controller — Hand Mode Entry Point
===========================================
CLI entry point for running the gesture-controlled virtual mouse
using MediaPipe bare-hand detection.

Usage:
    python Gesture_Controller.py [--camera INDEX] [--no-voice]
"""

import sys
import argparse

sys.path.insert(0, 'd:/guesture')
from protos import Config
from src.app import GestureApp


def parse_args():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Gesture Controlled Virtual Mouse — Hand Mode",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Gesture Reference:
  V Gesture (index + middle)     →  Move cursor
  Middle finger only             →  Left click
  Index finger only              →  Right click
  Index + Middle close together  →  Double click
  Pinch (thumb + index)          →  Volume (right hand) / Brightness (left hand)
  Pinky only                     →  Screenshot
  Fist                           →  No action / Stop drag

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
        "--detection-confidence",
        type=float,
        default=Config.DETECTION_CONFIDENCE,
        help=f"MediaPipe detection confidence (default: {Config.DETECTION_CONFIDENCE})",
    )
    parser.add_argument(
        "--tracking-confidence",
        type=float,
        default=Config.TRACKING_CONFIDENCE,
        help=f"MediaPipe tracking confidence (default: {Config.TRACKING_CONFIDENCE})",
    )
    parser.add_argument(
        "--smoothing",
        type=int,
        default=Config.SMOOTHING_FACTOR,
        help=f"Cursor smoothing factor (default: {Config.SMOOTHING_FACTOR})",
    )

    return parser.parse_args()


def main():
    """Main entry point for hand mode gesture controller."""
    args = parse_args()

    # Apply CLI overrides to config
    Config.CAMERA_INDEX = args.camera
    Config.DETECTION_CONFIDENCE = args.detection_confidence
    Config.TRACKING_CONFIDENCE = args.tracking_confidence
    Config.SMOOTHING_FACTOR = args.smoothing

    print(r"""
   ____           _                    ____            _             _ _
  / ___| ___  ___| |_ _   _ _ __ ___ / ___|___  _ __ | |_ _ __ ___ | | | ___ _ __
 | |  _ / _ \/ __| __| | | | '__/ _ \ |   / _ \| '_ \| __| '__/ _ \| | |/ _ \ '__|
 | |_| |  __/\__ \ |_| |_| | | |  __/ |__| (_) | | | | |_| | | (_) | | |  __/ |
  \____|\___||___/\__|\__,_|_|  \___|\____\___/|_| |_|\__|_|  \___/|_|_|\___|_|

                         ╔══════════════════════╗
                         ║   HAND TRACKING MODE  ║
                         ╚══════════════════════╝
    """)

    try:
        app = GestureApp(
            mode="hand",
            camera_index=args.camera,
            enable_voice=not args.no_voice,
        )
        app.run()
    except RuntimeError as e:
        print(f"\n[ERROR] {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
