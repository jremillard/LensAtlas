# Zoom projection lens F/5.6, 80 to 120 mm

- lens: US5504625A/example-1
- source: US5504625A
- example: Embodiment 1, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 6
- object: finite
- f_number: 5.6
- wavelength_um: 0.5876
- reading: AI

## Description

For a projector with a long space behind the lens, here 150 to 170 mm. The third group moves for
focusing. The table runs from the screen to the picture. By Asahi Optical (Pentax).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | object distance | d3 | d10 | d12 |
|---|---|---|---|---|
| 1 | inf | 1.5 | 46.05 | 53.31 |
| 2 | 3901.7 | 1.5 | 49 | 50.35 |
| 3 | 1901.3 | 1.5 | 51.95 | 47.4 |
| 4 | inf | 23.35 | 19.77 | 57.74 |
| 5 | 3794.9 | 23.35 | 26.43 | 51.07 |
| 6 | 1794.6 | 23.35 | 33.06 | 44.44 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.459 | 14.2 | 1.51633 / 64.1 |  |
| 2 | -73.64 | 2.5 | 1.62004 / 36.3 |  |
| 3 | -438.885 | d3 | air |  |
| 4 | -501.766 | 1.45 | 1.77250 / 49.6 |  |
| 5 | 26.501 | 14.63 | air |  |
| 6 | -72.655 | 1.2 | 1.77250 / 49.6 |  |
| 7 | 36.88 | 3 | 1.80518 / 25.4 |  |
| 8 | 134.963 | 6 | air |  |
| 9 | 97.117 | 4.8 | 1.48749 / 70.2 |  |
| 10 | -35.839 | d10 | air |  |
| 11 | 735.532 | 3 | 1.51633 / 64.1 |  |
| 12 | -150.572 | d12 | air |  |
| 13 | 199.033 | 2.5 | 1.72825 / 28.5 |  |
| 14 | 54.722 | 2.36 | air |  |
| 15 | 59.385 | 13.5 | 1.51633 / 64.1 |  |
| 16 | -73.52 | 170 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.1 | printed | text before the table of example 1 |
| bf_1 | distance from the last surface to the image | position 1 | 170 | mm | 0.1 | printed | text before the table of example 1 (fb) |
| m_2 | magnification | position 2 | -0.02 |  | 0.0002 | printed | table of the spaces |
| bf_2 | distance from the last surface to the image | position 2 | 170 | mm | 0.1 | printed | text before the table of example 1 (fb) |
| m_3 | magnification | position 3 | -0.04 |  | 0.0002 | printed | table of the spaces |
| bf_3 | distance from the last surface to the image | position 3 | 170 | mm | 0.1 | printed | text before the table of example 1 (fb) |
| f_4 | focal length | position 4 | 120 | mm | 0.1 | printed | text before the table of example 1 |
| bf_4 | distance from the last surface to the image | position 4 | 170 | mm | 0.1 | printed | text before the table of example 1 (fb) |
| m_5 | magnification | position 5 | -0.03 |  | 0.0002 | printed | table of the spaces |
| bf_5 | distance from the last surface to the image | position 5 | 170 | mm | 0.1 | printed | text before the table of example 1 (fb) |
| m_6 | magnification | position 6 | -0.06 |  | 0.0002 | printed | table of the spaces |
| bf_6 | distance from the last surface to the image | position 6 | 170 | mm | 0.1 | printed | text before the table of example 1 (fb) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the wide end, 4 to 6 the long end; the first of each is for a far screen. The
  screen distance is not printed, only the magnification. The object distances here follow from it,
  and the image then stays at the printed distance.
- Tables 3 and 4 of the patent give two other ways to focus the same lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
