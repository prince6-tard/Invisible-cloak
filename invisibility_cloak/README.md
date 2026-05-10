# 🪄 Harry Potter Invisibility Cloak — OpenCV

Real-time chroma-keying demo using Python + OpenCV.

## Setup
```bash
pip install -r requirements.txt
python cloak.py
```

## How to use
1. Run the script — **stand CLEAR** of the camera for 3 seconds while it captures the background
2. Wrap yourself in a **bright red, green, or blue sheet/cloth**
3. Watch yourself disappear! 🧙

## Controls
| Key | Action |
|-----|--------|
| `SPACE` | Re-capture background |
| `C` | Cycle cloak color (Red → Green → Blue) |
| `M` | Toggle raw mask debug view |
| `Q` / `ESC` | Quit |

## Best practices
- Use a **solid, bright, single-color** cloth — avoid patterns
- Ensure **good, even lighting** (avoid shadows on the cloak)
- Keep the **background static** — no moving objects while capturing
- Stand **2+ feet from the camera** for cleaner edges

## How it works
```
Camera frame → BGR→HSV → Color threshold → Binary mask
                                              ↓
Background frame ──────────────────→ Composite → Display
```