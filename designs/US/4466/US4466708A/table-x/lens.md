# Zoom lens, 10 elements, 82.7 to 193.7 mm

- lens: US4466708A/table-x
- source: US4466708A
- example: TABLE X in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.7 to 193.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 82.7 to 193.7 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1 behind surface 13, as printed in the patent.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 21.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d17 |
|---|---|---|---|---|
| 1 | 82.7 | 8.26 | 53.4 | 70.06552 |
| 2 | 135.2 | 22.7 | 28.5 | 69.99117 |
| 3 | 193.7 | 29.6 | 0.687 | 69.84159 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.44 | 3 | 1.785 / 26.1 | element 1 |
| 2 | 43.22 | 8.1 | 1.517 / 64.2 | element 2 |
| 3 | 203.2 | 0.1 | air |  |
| 4 | 80.51 | 6 | 1.517 / 64.2 | element 3 |
| 5 | -580.67 | d5 | air |  |
| 6 | 114.92 | 2 | 1.773 / 49.6 | element 4 |
| 7 | 58.85 | 3.02 | air |  |
| 8 | -78.6 | 2 | 1.743 / 49.2 | element 5 |
| 9 | 23.35 | 5.05 | 1.805 / 25.5 | element 6 |
| 10 | 66.13 | d10 | air |  |
| 11 | 29.27 | 8.5 | 1.569 / 56 | element 7 |
| 12 | -27.35 | 1.5 | 1.785 / 25.7 | element 8 |
| 13 | -205.3 | 15.4 | air |  |
| 14 | 225.27 | 3.6 | 1.805 / 25.5 | element 9 |
| 15 | -36.08 | 4.93 | air |  |
| 16 | -21.59 | 1.5 | 1.699 / 30.1 | element 10 |
| 17 | -313.89 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.7 | mm | 0.3353261165 | printed | TABLE X in text.md |
| f_2 | focal length | position 2 | 135.2 | mm | 0.3353261165 | printed | TABLE X in text.md |
| f_3 | focal length | position 3 | 193.7 | mm | 0.3353261165 | printed | TABLE X in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls its tables a substantial description: the numbers are rounded. The table gives the
  focal lengths 82.8, 135.2, 193.4 (printed 82.7, 135.2, 193.7) and the lengths from the first
  surface to the image 196.4, 185.9, 164.8 (printed 196.2, 185.8, 164.8).
- The index of the fifth element is not in the table. Used here: 1.743 with the Abbe number 49.2,
  the glass of the same element in table III. With it the focal lengths and the length come out as
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
