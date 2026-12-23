# Colour detection

Masks yellow in the webcam picture by its HSV range and draws a box from the matching area.

**More:** https://m-abdullah-ab.vercel.app/notebooks

![The box drawn on a synthetic test picture](output.png)

The picture is the program's box drawing run on a generated test image, not on a webcam frame.

## Run it

```sh
pip install -r requirements.txt
python Color_detection.py
```

Press `q` to quit.

## Tests

```sh
pip install pytest
pytest
```

Tested: the box position on generated pictures. Not tested: the webcam and the window.

## Limits

- Needs a webcam.
- One box is drawn around all yellow areas together.
