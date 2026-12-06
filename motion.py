"""Detect changed regions in local, authorized video files."""
import argparse
from pathlib import Path
import cv2
import numpy as np


def motion_boxes(previous, current, threshold=25, min_area=400):
    if previous.shape != current.shape:
        raise ValueError('Frames must have the same dimensions')
    a = cv2.GaussianBlur(cv2.cvtColor(previous, cv2.COLOR_BGR2GRAY), (5, 5), 0)
    b = cv2.GaussianBlur(cv2.cvtColor(current, cv2.COLOR_BGR2GRAY), (5, 5), 0)
    _, mask = cv2.threshold(cv2.absdiff(a, b), threshold, 255, cv2.THRESH_BINARY)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    return sorted(cv2.boundingRect(c) for c in contours if cv2.contourArea(c) >= min_area)


def self_test():
    empty = np.zeros((160, 240, 3), dtype=np.uint8)
    changed = empty.copy()
    cv2.rectangle(changed, (50, 40), (110, 100), (255, 255, 255), -1)
    assert not motion_boxes(empty, empty)
    boxes = motion_boxes(empty, changed)
    assert len(boxes) == 1 and boxes[0][2] >= 50
    print('PASS: static and changed synthetic frames')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('video', nargs='?')
    parser.add_argument('--self-test', action='store_true')
    args = parser.parse_args()
    if args.self_test:
        self_test()
        return
    if not args.video or not Path(args.video).is_file():
        parser.error('Supply a local video file or --self-test')
    cap = cv2.VideoCapture(args.video)
    try:
        ok, previous = cap.read()
        if not ok:
            raise RuntimeError('Could not decode the first frame')
        index = 0
        while True:
            ok, current = cap.read()
            if not ok:
                break
            index += 1
            boxes = motion_boxes(previous, current)
            if boxes:
                print(f'frame={index} regions={boxes}')
            previous = current
        print(f'Compared frames: {index}')
    finally:
        cap.release()


if __name__ == '__main__':
    main()
