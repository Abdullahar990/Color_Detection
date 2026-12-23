# Colour detection

Masks yellow in the webcam picture by its HSV range and draws a box from the matching area.

**More:** https://portfolio-zeta-flame-50.vercel.app/notebooks

## Run it

```sh
pip install opencv-python pillow numpy
python Color_detection.py
```

Press `q` to quit.

## Limits

- Needs a webcam.
- The box can be too large when the object is not near the top left corner, because corner coordinates are used as width and height.
