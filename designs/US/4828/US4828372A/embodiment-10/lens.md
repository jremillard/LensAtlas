# Zoom lens, 10 elements, 36.5 to 116 mm

- lens: US4828372A/embodiment-10
- source: US4828372A
- example: Illustrative Embodiment 10 (Table 19) in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 36.5 to 116
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Eastman Kodak Company from the patent "Wide-angle zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.5 to 116 mm. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d17 | d19 |
|---|---|---|---|---|
| 1 | 36.5 | 44.37 | 2.92 | 25.27373 |
| 2 | 50 | 27.24 | 12.79 | 25.24349 |
| 3 | 85 | 8.19 | 38.42 | 25.07135 |
| 4 | 116 | 0.92 | 61.12 | 24.85286 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.94 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 23.81 | 9.69 | air |  |
| 3 | -110.79 | 1.8 | 1.8042 / 46.5 | element 2 |
| 4 | 897.67 | 0.1 | air |  |
| 5 | 37.85 | 3.45 | 1.84666 / 23.6 | element 3 |
| 6 | 68.56 | d6 | air |  |
| 7 | 69.28 | 3.6 | 1.60311 / 60.7 | element 4 |
| 8 | -59.48 | 0.1 | air |  |
| 9 | 21.06 | 6.57 | 1.5168 / 64.2 | element 5 |
| 10 | -55.75 | 1 | 1.8061 / 33.3 | element 6 |
| 11 | 38.81 | 14.99 | air |  |
| 12 | -44.87 | 2.1 | 1.48749 / 70.4 | element 7 |
| 13 | -23.61 | 4.18 | air |  |
| 14 | 54.16 | 2.3 | 1.63854 / 55.5 | element 8 |
| 15 | -133.45 | 2.06 | air |  |
| 16 | -18.38 | 1.1 | 1.48749 / 70.4 | element 9 |
| 17 | 55.97 | d17 | air |  |
| 18 | -89.21 | 3 | 1.48749 / 70.4 | element 10 |
| 19 | -43.73 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.5 | mm | 0.146 | printed | Illustrative Embodiment 10 (Table 19) in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Illustrative Embodiment 10 (Table 19) in text.md |
| f_3 | focal length | position 3 | 85 | mm | 0.34 | printed | Illustrative Embodiment 10 (Table 19) in text.md |
| f_4 | focal length | position 4 | 116 | mm | 0.464 | printed | Illustrative Embodiment 10 (Table 19) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent also gives the free diameter of each surface; they are not copied here. The F-number is
  not printed.
- The last printed distance is 25 mm. The calculated image lies 24.85 to 25.27 mm behind the last
  surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
