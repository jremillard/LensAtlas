# Zoom lens, 11 elements, 71 to 197.97 mm

- lens: US4466708A/table-v
- source: US4466708A
- example: TABLE V in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71 to 197.97
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 11 elements with spherical
surfaces only. The focal length is 71 to 197.97 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 15. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 21.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d19 |
|---|---|---|---|---|
| 1 | 71 | 1.5 | 66.39 | 39.7988 |
| 2 | 135 | 15.96 | 33.69 | 38.1872 |
| 3 | 197.97 | 21.07 | 1.5 | 35.77357 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.68 | 3.5 | 1.805 / 25.5 | element 1 |
| 2 | 42.51 | 9.5 | 1.658 / 50.9 | element 2 |
| 3 | -676.67 | 0.35 | air |  |
| 4 | 77.45 | 6.6 | 1.487 / 70.4 | element 3 |
| 5 | 1302.78 | d5 | air |  |
| 6 | -470.54 | 2 | 1.743 / 49.2 | element 4 |
| 7 | 47.24 | 4.8 | air |  |
| 8 | -80.37 | 2 | 1.743 / 49.2 | element 5 |
| 9 | 28.12 | 5 | 1.805 / 25.5 | element 6 |
| 10 | 186.79 | d10 | air |  |
| 11 | 60.07 | 3.5 | 1.487 / 70.4 | element 7 |
| 12 | -184.06 | 0.2 | air |  |
| 13 | 34.35 | 6.5 | 1.487 / 70.4 | element 8 |
| 14 | -75.82 | 1.5 | 1.728 / 28.3 | element 9 |
| 15 | 192.84 | 48.78 | air |  |
| 16 | -19.45 | 2 | 1.806 / 40.7 | element 10 |
| 17 | -42.98 | 0.3 | air |  |
| 18 | 186.54 | 4 | 1.717 / 29.5 | element 11 |
| 19 | -75.15 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71 | mm | 6.2691753145 | printed | TABLE V in text.md |
| f_2 | focal length | position 2 | 135 | mm | 6.2691753145 | printed | TABLE V in text.md |
| f_3 | focal length | position 3 | 197.97 | mm | 6.2691753145 | printed | TABLE V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls its tables a substantial description: the numbers are rounded. The table gives the
  focal lengths 72.2, 135.5, 192.3 (printed 71, 135, 197.97) and the lengths from the first surface
  to the image 208.2, 188.4, 158.9 (printed 207.32, 189.08, 161.98).
- No single changed digit explains the difference for certain, so everything is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
