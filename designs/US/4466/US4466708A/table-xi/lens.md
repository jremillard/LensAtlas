# Zoom lens, 10 elements, 82.6 to 193.6 mm

- lens: US4466708A/table-xi
- source: US4466708A
- example: TABLE XI in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.6 to 193.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 82.6 to 193.6 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 21.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d19 |
|---|---|---|---|---|
| 1 | 82.6 | 2.2 | 53.4 | 89.33428 |
| 2 | 135.1 | 16.6 | 28.4 | 89.79362 |
| 3 | 193.6 | 23.5 | 0.7 | 90.08317 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.9 | 3 | 1.785 / 26.1 | element 1 |
| 2 | 39.4 | 8.1 | 1.517 / 64.2 | element 2 |
| 3 | 143.15 | 0.1 | air |  |
| 4 | 69.85 | 6 | 1.517 / 64.2 | element 3 |
| 5 | -366.91 | d5 | air |  |
| 6 | 125.63 | 2 | 1.834 / 37.3 | element 4 |
| 7 | 65.49 | 3.85 | air |  |
| 8 | -79.89 | 2 | 1.756 / 48.3 | element 5 |
| 9 | 22.26 | 5.05 | 1.805 / 25.5 | element 6 |
| 10 | 66.31 | d10 | air |  |
| 11 | infinity | 0.5 | air | stop |
| 12 | 27.73 | 5 | 1.537 / 61.1 | element 7 |
| 13 | -78.71 | 0.15 | air |  |
| 14 | 23.4 | 3.9 | 1.489 / 74.9 | element 8 |
| 15 | 67.23 | 1.3 | air |  |
| 16 | -98.07 | 2.4 | 1.66 / 33.4 | element 9 |
| 17 | 20.17 | 4.5 | air |  |
| 18 | 222.67 | 3.5 | 1.796 / 25.6 | element 10 |
| 19 | -134.85 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.6 | mm | 1.3483694501 | printed | TABLE XI in text.md |
| f_2 | focal length | position 2 | 135.1 | mm | 1.3483694501 | printed | TABLE XI in text.md |
| f_3 | focal length | position 3 | 193.6 | mm | 1.3483694501 | printed | TABLE XI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls its tables a substantial description: the numbers are rounded. The table gives the
  focal lengths 82.2, 135.2, 194.8 (printed 82.6, 135.1, 193.6) and the lengths from the first
  surface to the image 196.3, 186.1, 165.6 (printed 196.2, 185.7, 164.8).
- The index of the sixth element is not in the table. Used here: 1.805 with the Abbe number 25.5,
  the glass of the same element in the other tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
