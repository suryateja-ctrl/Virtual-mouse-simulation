"""
Gesture Controlled Virtual Mouse
================================
Gesture enum definitions, hand labels, and configuration constants
used across all modules.
"""

from enum import IntEnum


# ──────────────────────────────────────────────
#  Gesture Definitions
# ──────────────────────────────────────────────

class Gest(IntEnum):
    """
    Enum for all recognized hand gestures.
    Each gesture maps to a specific mouse/system action.
    """
    FIST            = 0   # All fingers closed → no action / freeze
    PINCH_MAJOR     = 1   # Thumb + Index pinch (dominant hand) → volume/brightness
    PINCH_MINOR     = 2   # Thumb + Index pinch (non-dominant hand) → scroll
    V_GEST          = 3   # Index + Middle fingers up → cursor movement
    TWO_FINGER_CLOSED = 4 # Index + Middle up but close together → double click
    MID             = 5   # Only middle finger up → left click
    INDEX           = 6   # Only index finger up → right click
    PINKY           = 7   # Only pinky finger up → screenshot


class HLabel(IntEnum):
    """
    Enum for hand classification.
    MINOR = non-dominant hand, MAJOR = dominant hand.
    """
    MINOR = 0
    MAJOR = 1


# ──────────────────────────────────────────────
#  Landmark IDs (MediaPipe 21-point hand model)
# ──────────────────────────────────────────────

class LandmarkID:
    """Named constants for MediaPipe hand landmark indices."""
    WRIST              = 0
    THUMB_CMC          = 1
    THUMB_MCP          = 2
    THUMB_IP           = 3
    THUMB_TIP          = 4
    INDEX_FINGER_MCP   = 5
    INDEX_FINGER_PIP   = 6
    INDEX_FINGER_DIP   = 7
    INDEX_FINGER_TIP   = 8
    MIDDLE_FINGER_MCP  = 9
    MIDDLE_FINGER_PIP  = 10
    MIDDLE_FINGER_DIP  = 11
    MIDDLE_FINGER_TIP  = 12
    RING_FINGER_MCP    = 13
    RING_FINGER_PIP    = 14
    RING_FINGER_DIP    = 15
    RING_FINGER_TIP    = 16
    PINKY_MCP          = 17
    PINKY_PIP          = 18
    PINKY_DIP          = 19
    PINKY_TIP          = 20

    # Convenient groupings
    FINGERTIPS = [THUMB_TIP, INDEX_FINGER_TIP, MIDDLE_FINGER_TIP,
                  RING_FINGER_TIP, PINKY_TIP]

    # PIP joints (used for finger-up detection)
    FINGER_PIPS = [THUMB_IP, INDEX_FINGER_PIP, MIDDLE_FINGER_PIP,
                   RING_FINGER_PIP, PINKY_PIP]


# ──────────────────────────────────────────────
#  Configuration Constants
# ──────────────────────────────────────────────

class Config:
    """Global configuration constants for the gesture controller."""

    # ── Camera ──
    CAMERA_INDEX        = 0
    FRAME_WIDTH         = 640
    FRAME_HEIGHT        = 480

    # ── MediaPipe ──
    MAX_HANDS           = 1
    DETECTION_CONFIDENCE = 0.7
    TRACKING_CONFIDENCE  = 0.7

    # ── Cursor Control ──
    SMOOTHING_FACTOR    = 5       # Higher = smoother, more lag (range: 3–10)
    FRAME_MARGIN        = 0.15    # Margin from camera edge (fraction of frame)

    # ── Gesture Thresholds ──
    PINCH_THRESHOLD     = 40      # Pixels – distance below which a pinch is detected
    PINCH_RELEASE       = 60      # Pixels – distance above which a pinch is released (hysteresis)
    CLICK_COOLDOWN_MS   = 400     # Milliseconds between repeated clicks
    GESTURE_HOLD_FRAMES = 3       # Frames a gesture must be held before activation

    # ── Scroll ──
    SCROLL_SPEED        = 5       # Scroll "clicks" per detected scroll gesture

    # ── Volume & Brightness ──
    PINCH_MIN_DISTANCE  = 15      # Minimum pinch distance (pixels) for volume/brightness mapping
    PINCH_MAX_DISTANCE  = 200     # Maximum pinch distance (pixels) for volume/brightness mapping

    # ── Glove Mode ──
    # Default HSV range for blue glove (can be overridden via calibration)
    GLOVE_HSV_LOWER     = (100, 150, 50)
    GLOVE_HSV_UPPER     = (140, 255, 255)
    GLOVE_MIN_AREA      = 3000    # Minimum contour area to consider as glove

    # ── Voice Assistant ──
    VOICE_RATE          = 150     # Words per minute for TTS
    VOICE_VOLUME        = 0.9    # TTS volume (0.0–1.0)
    LISTEN_TIMEOUT      = 5       # Seconds to wait for voice input
    AMBIENT_NOISE_DURATION = 0.5  # Seconds to calibrate ambient noise

    # ── Display ──
    WINDOW_NAME         = "Gesture Controller"
    SHOW_LANDMARKS      = True
    SHOW_FPS            = True
    OVERLAY_COLOR       = (0, 255, 0)    # Green
    TEXT_COLOR           = (255, 255, 255) # White
    FONT_SCALE          = 0.7
