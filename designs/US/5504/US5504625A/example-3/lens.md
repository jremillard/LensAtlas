# Zoom projection lens F/5.6, 80 to 120 mm

- lens: US5504625A/example-3
- source: US5504625A
- example: Embodiment 3, in text.md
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
| 1 | inf | 1.5 | 50 | 47.45 |
| 2 | 3898.2 | 1.5 | 53.5 | 43.95 |
| 3 | 1898.2 | 1.5 | 56.99 | 40.46 |
| 4 | inf | 25.2 | 21.3 | 52.45 |
| 5 | 3787.2 | 25.2 | 29.21 | 44.55 |
| 6 | 1787.1 | 25.2 | 37.04 | 36.71 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.017 | 15 | 1.51633 / 64.1 |  |
| 2 | -76.455 | 2.5 | 1.62004 / 36.3 |  |
| 3 | -668.136 | d3 | air |  |
| 4 | 1553.364 | 1.45 | 1.77250 / 49.6 |  |
| 5 | 28.808 | 5.52 | air |  |
| 6 | -80.704 | 1.2 | 1.77250 / 49.6 |  |
| 7 | 36.592 | 4 | 1.80518 / 25.4 |  |
| 8 | 157.547 | 14.22 | air |  |
| 9 | 115.942 | 6 | 1.48749 / 70.2 |  |
| 10 | -51.241 | d10 | air |  |
| 11 | 572.315 | 3 | 1.51633 / 64.1 |  |
| 12 | -194.478 | d12 | air |  |
| 13 | 164.724 | 2.5 | 1.72825 / 28.5 |  |
| 14 | 53.942 | 2.39 | air |  |
| 15 | 58.519 | 13.2 | 1.51633 / 64.1 |  |
| 16 | -78.439 | 170 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.1 | printed | text before the table of example 3 |
| bf_1 | distance from the last surface to the image | position 1 | 170 | mm | 0.1 | printed | text before the table of example 3 (fb) |
| m_2 | magnification | position 2 | -0.02 |  | 0.0002 | printed | table of the spaces |
| bf_2 | distance from the last surface to the image | position 2 | 170 | mm | 0.1 | printed | text before the table of example 3 (fb) |
| m_3 | magnification | position 3 | -0.04 |  | 0.0002 | printed | table of the spaces |
| bf_3 | distance from the last surface to the image | position 3 | 170 | mm | 0.1 | printed | text before the table of example 3 (fb) |
| f_4 | focal length | position 4 | 120 | mm | 0.1 | printed | text before the table of example 3 |
| bf_4 | distance from the last surface to the image | position 4 | 170 | mm | 0.1 | printed | text before the table of example 3 (fb) |
| m_5 | magnification | position 5 | -0.03 |  | 0.0002 | printed | table of the spaces |
| bf_5 | distance from the last surface to the image | position 5 | 170 | mm | 0.1 | printed | text before the table of example 3 (fb) |
| m_6 | magnification | position 6 | -0.06 |  | 0.0002 | printed | table of the spaces |
| bf_6 | distance from the last surface to the image | position 6 | 170 | mm | 0.1 | printed | text before the table of example 3 (fb) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the wide end, 4 to 6 the long end; the first of each is for a far screen. The
  screen distance is not printed, only the magnification. The object distances here follow from it,
  and the image then stays at the printed distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
