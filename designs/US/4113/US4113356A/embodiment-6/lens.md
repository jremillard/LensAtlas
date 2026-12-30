# Zoom lens, 19 elements, 16 to 192 mm

- lens: US4113356A/embodiment-6
- source: US4113356A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 192
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system with high zooming ratio".
It has 19 elements with spherical surfaces only. The focal length is 16 to 192 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d19 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 16 | not given | not given | 0.97 | 67.49 | 2.13 | 33.82763 |
| 2 | 55.43 | not given | not given | 43.69 | 13.97 | 12.93 | 33.83641 |
| 3 | 192 | not given | not given | 64.47 | 3.99 | 2.13 | 33.83839 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 214.145 | 12 | 1.56873 / 63.16 |  |
| 2 | -331.621 | 0.2 | air |  |
| 3 | 163.002 | 10.5 | 1.56873 / 63.16 |  |
| 4 | -1259.87 | 3.5 | air |  |
| 5 | -277.248 | 3.5 | 1.76182 / 26.55 |  |
| 6 | 332.597 | 0.2 | air |  |
| 7 | 94.687 | 13 | 1.48749 / 70.15 |  |
| 8 | -1639.118 | d8 | air |  |
| 9 | -138.707 | 3.5 | 1.7725 / 49.6 |  |
| 10 | -70.125 | 1.5 | 1.62374 / 47.1 |  |
| 11 | 38.021 | 3 | air |  |
| 12 | 251.015 | 1 | 1.58913 / 61.11 |  |
| 13 | 28.58 | 6.5 | air |  |
| 14 | -74.981 | 1 | 1.51633 / 64.15 |  |
| 15 | 23.871 | 4 | 1.78472 / 25.71 |  |
| 16 | 69.895 | d16 | air |  |
| 17 | -37.62 | 1.1 | 1.51823 / 58.96 |  |
| 18 | 29.953 | 2.8 | 1.54072 / 47.2 |  |
| 19 | infinity | d19 | air |  |
| 20 | 287.733 | 3.2 | 1.48749 / 70.15 |  |
| 21 | -49.058 | 0.2 | air |  |
| 22 | 84.811 | 2.8 | 1.48749 / 70.15 |  |
| 23 | -199.315 | 2.069 | air |  |
| 24 | 87.487 | 5 | 1.47069 / 67.39 |  |
| 25 | -1092.277 | 0.4 | air |  |
| 26 | 33.706 | 9 | 1.47069 / 67.39 |  |
| 27 | -49.508 | 2 | 1.8061 / 40.92 |  |
| 28 | 124.395 | 18 | air |  |
| 29 | 87.234 | 2 | 1.80518 / 25.43 |  |
| 30 | 33.28 | 3 | air |  |
| 31 | 150.972 | 6.5 | 1.47069 / 67.39 |  |
| 32 | -45.363 | 0.3 | air |  |
| 33 | 31.936 | 6.5 | 1.47069 / 67.39 |  |
| 34 | -619.487 | d34 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | embodiment 6 in text.md |
| f_2 | focal length | position 2 | 55.43 | mm | 0.222 | printed | embodiment 6 in text.md |
| f_3 | focal length | position 3 | 192 | mm | 0.768 | printed | embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: radius 17 is printed 37.62 and radius 21 as -39.058. With -37.62 the third
  group has its printed focal length (-76.8) and with -49.058 the fourth one (50.864; 45.09 as
  printed). The zoom focal lengths then come out within 0.13 percent and the image stays at one
  place.
- The printed focal lengths of the five groups follow from the table: 118 (calculated 118.00), -20
  (calculated -20.00), -76.8 (calculated -76.82), 50.864 (calculated 50.86), 55.709 (calculated
  55.78) mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
