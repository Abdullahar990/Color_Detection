import numpy as np

from Color_detection import draw_box, find_box

YELLOW = [0, 255, 255]


def frame_with_square():
    frame = np.zeros((200, 300, 3), np.uint8)
    frame[100:140, 180:250] = YELLOW
    return frame


def test_box_matches_the_yellow_area():
    assert find_box(frame_with_square(), YELLOW) == (180, 100, 250, 140)


def test_no_box_without_yellow():
    assert find_box(np.zeros((50, 50, 3), np.uint8), YELLOW) is None


def test_drawn_box_does_not_extend_past_the_area():
    frame = draw_box(frame_with_square(), YELLOW)
    ys, xs = np.nonzero((frame == [0, 255, 0]).all(axis=2))
    assert xs.max() <= 252 and ys.max() <= 142
