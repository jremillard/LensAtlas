# Zoom lens, 19 elements, 16 to 192 mm

- lens: US4113356A/embodiment-4
- source: US4113356A
- example: Embodiment 4, in text.md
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
| 1 | 16 | not given | not given | 2.65 | 72.1 | 1.59 | 24.10199 |
| 2 | 55.43 | not given | not given | 46.28 | 17.08 | 12.98 | 24.09766 |
| 3 | 192 | not given | not given | 67.74 | 7.01 | 1.59 | 24.09119 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.553 | 13 | 1.58913 / 61.11 |  |
| 2 | 857.977 | 0.2 | air |  |
| 3 | 184.829 | 3 | 1.80518 / 25.43 |  |
| 4 | 87.288 | 3.5 | air |  |
| 5 | 99.474 | 13.5 | 1.56873 / 63.16 |  |
| 6 | 621.58 | 0.2 | air |  |
| 7 | 95.396 | 10.5 | 1.56873 / 63.16 |  |
| 8 | 504.051 | d8 | air |  |
| 9 | 243.444 | 6 | 1.80518 / 25.43 |  |
| 10 | -80.163 | 1.8 | 1.6935 / 53.34 |  |
| 11 | 37.603 | 4.2 | air |  |
| 12 | -241.36 | 3.8 | 1.80518 / 25.43 |  |
| 13 | -62.447 | 1.2 | 1.6935 / 53.34 |  |
| 14 | 65.878 | 4.5 | air |  |
| 15 | -37.701 | 1.2 | 1.62041 / 60.27 |  |
| 16 | 309.752 | d16 | air |  |
| 17 | -36.678 | 0.8 | 1.55963 / 61.14 |  |
| 18 | 35.175 | 2.4 | 1.54814 / 45.78 |  |
| 19 | -198.614 | d19 | air |  |
| 20 | 194.216 | 2.8 | 1.51633 / 64.15 |  |
| 21 | -62.779 | 0.2 | air |  |
| 22 | 77.005 | 2.5 | 1.51633 / 64.15 |  |
| 23 | -218.172 | 0.061 | air |  |
| 24 | 171.27 | 2.5 | 1.51633 / 64.15 |  |
| 25 | -346.014 | 0.2 | air |  |
| 26 | 26.364 | 11 | 1.51454 / 54.69 |  |
| 27 | -28.399 | 1.8 | 1.7552 / 27.51 |  |
| 28 | -122.545 | 10.8 | air |  |
| 29 | 97.359 | 1.8 | 1.7552 / 27.51 |  |
| 30 | 16.704 | 9.5 | air |  |
| 31 | 68.984 | 3.5 | 1.54814 / 45.78 |  |
| 32 | -383.822 | 0.2 | air |  |
| 33 | 27.419 | 4.5 | 1.54814 / 45.78 |  |
| 34 | -119.733 | d34 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | embodiment 4 in text.md |
| f_2 | focal length | position 2 | 55.43 | mm | 0.222 | printed | embodiment 4 in text.md |
| f_3 | focal length | position 3 | 192 | mm | 0.768 | printed | embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected: radius 3 is printed 194.829 and radius 15 as 37.701. With 184.829 the first
  group has its printed focal length (123.00; 126.14 as printed) and with -37.701 the second one
  (-20.50). The printed zoom focal lengths then come out within 0.02 percent and the image stays at
  one place.
- The printed focal lengths of the five groups follow from the table: 123 (calculated 123.00), -20.5
  (calculated -20.50), -78.5 (calculated -78.50), 50.551 (calculated 50.55), 52.662 (calculated
  52.66) mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
