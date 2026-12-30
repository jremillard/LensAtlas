# Zoom projection lens F/5.6, 80 to 120 mm

- lens: US5504625A/example-2
- source: US5504625A
- example: Embodiment 2, in text.md
- type: zoom projection lens
- elements: 8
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

| position | object distance | d3 | d9 | d11 |
|---|---|---|---|---|
| 1 | inf | 1.5 | 42.14 | 52.12 |
| 2 | 3886.1 | 1.5 | 44.95 | 49.31 |
| 3 | 1885.9 | 1.5 | 47.77 | 46.48 |
| 4 | inf | 22.62 | 17.65 | 55.5 |
| 5 | 3762.9 | 22.62 | 23.94 | 49.2 |
| 6 | 1762 | 22.62 | 30.33 | 42.81 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.389 | 13.5 | 1.51633 / 64.1 |  |
| 2 | -66.501 | 2.5 | 1.62004 / 36.3 |  |
| 3 | -301.357 | d3 | air |  |
| 4 | -1439.135 | 1.45 | 1.77250 / 49.6 |  |
| 5 | 23.611 | 16.07 | air |  |
| 6 | -43.287 | 3 | 1.77250 / 49.6 |  |
| 7 | -1375.094 | 1.34 | air |  |
| 8 | 124.961 | 5 | 1.58144 / 40.8 |  |
| 9 | -32.25 | d9 | air |  |
| 10 | 430.95 | 3 | 1.51633 / 64.1 |  |
| 11 | -107.424 | d11 | air |  |
| 12 | 315.124 | 2.5 | 1.72825 / 28.5 |  |
| 13 | 52.146 | 2.38 | air |  |
| 14 | 57.396 | 13.5 | 1.51633 / 64.1 |  |
| 15 | -64.371 | 150.02 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 80 | mm | 0.1 | printed | text before the table of example 2 |
| bf_1 | distance from the last surface to the image | position 1 | 150.02 | mm | 0.1 | printed | text before the table of example 2 (fb) |
| m_2 | magnification | position 2 | -0.02 |  | 0.0002 | printed | table of the spaces |
| bf_2 | distance from the last surface to the image | position 2 | 150.02 | mm | 0.1 | printed | text before the table of example 2 (fb) |
| m_3 | magnification | position 3 | -0.04 |  | 0.0002 | printed | table of the spaces |
| bf_3 | distance from the last surface to the image | position 3 | 150.02 | mm | 0.1 | printed | text before the table of example 2 (fb) |
| f_4 | focal length | position 4 | 120 | mm | 0.1 | printed | text before the table of example 2 |
| bf_4 | distance from the last surface to the image | position 4 | 150.02 | mm | 0.1 | printed | text before the table of example 2 (fb) |
| m_5 | magnification | position 5 | -0.03 |  | 0.0002 | printed | table of the spaces |
| bf_5 | distance from the last surface to the image | position 5 | 150.02 | mm | 0.1 | printed | text before the table of example 2 (fb) |
| m_6 | magnification | position 6 | -0.06 |  | 0.0002 | printed | table of the spaces |
| bf_6 | distance from the last surface to the image | position 6 | 150.02 | mm | 0.1 | printed | text before the table of example 2 (fb) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the wide end, 4 to 6 the long end; the first of each is for a far screen. The
  screen distance is not printed, only the magnification. The object distances here follow from it,
  and the image then stays at the printed distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
