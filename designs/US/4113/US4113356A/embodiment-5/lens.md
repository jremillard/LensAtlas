# Zoom lens, 18 elements, 16 to 192 mm

- lens: US4113356A/embodiment-5
- source: US4113356A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 192
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system with high zooming ratio".
It has 18 elements with spherical surfaces only. The focal length is 16 to 192 mm. The table gives 3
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

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 16 | not given | not given | 2.94 | 65.27 | 2.14 | 36.11502 |
| 2 | 55.43 | not given | not given | 45.66 | 11.75 | 12.95 | 36.10843 |
| 3 | 192 | not given | not given | 66.45 | 1.76 | 2.14 | 36.10777 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 222.863 | 12 | 1.56873 / 63.16 |  |
| 2 | -324.366 | 0.2 | air |  |
| 3 | 163.746 | 10.5 | 1.56873 / 63.16 |  |
| 4 | -1106.264 | 3.5 | air |  |
| 5 | -247.772 | 3.5 | 1.76182 / 26.55 |  |
| 6 | 341.708 | 0.2 | air |  |
| 7 | 94.481 | 13 | 1.48749 / 70.15 |  |
| 8 | -816.61 | d8 | air |  |
| 9 | -142.872 | 1 | 1.65844 / 50.9 |  |
| 10 | 38.188 | 6 | air |  |
| 11 | 238.915 | 1 | 1.65844 / 50.9 |  |
| 12 | 28.492 | 6.5 | air |  |
| 13 | -77.07 | 1 | 1.51633 / 64.15 |  |
| 14 | 24.079 | 4 | 1.78472 / 25.71 |  |
| 15 | 106.026 | d15 | air |  |
| 16 | -38.151 | 1.1 | 1.51823 / 58.96 |  |
| 17 | 29.987 | 2.8 | 1.54072 / 47.2 |  |
| 18 | 2871.455 | d18 | air |  |
| 19 | 304.397 | 3.2 | 1.48749 / 70.15 |  |
| 20 | -48.494 | 0.2 | air |  |
| 21 | 87.1 | 2.8 | 1.48749 / 70.15 |  |
| 22 | -189.365 | 0.304 | air |  |
| 23 | 90.349 | 5 | 1.47069 / 67.39 |  |
| 24 | -1331.652 | 0.4 | air |  |
| 25 | 34.467 | 9 | 1.47069 / 67.39 |  |
| 26 | -48.453 | 2 | 1.8061 / 40.92 |  |
| 27 | 117.339 | 18 | air |  |
| 28 | 88.057 | 2 | 1.80518 / 25.43 |  |
| 29 | 32.739 | 3 | air |  |
| 30 | 148.485 | 6.5 | 1.47069 / 67.39 |  |
| 31 | -45.295 | 0.3 | air |  |
| 32 | 31.821 | 6.5 | 1.47069 / 67.39 |  |
| 33 | -273.756 | d33 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | embodiment 5 in text.md |
| f_2 | focal length | position 2 | 55.43 | mm | 0.222 | printed | embodiment 5 in text.md |
| f_3 | focal length | position 3 | 192 | mm | 0.768 | printed | embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index of surface 11 is printed 1.65440 with the Abbe number 50.90. With
  1.65844, the glass of surface 9 with the same Abbe number, the second group has its printed focal
  length (20.00; 20.06 as printed).
- The printed focal lengths of the five groups follow from the table: 118 (calculated 118.00), -20
  (calculated -20.00), -76.8 (calculated -76.80), 50.864 (calculated 50.86), 55.709 (calculated
  55.79) mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
