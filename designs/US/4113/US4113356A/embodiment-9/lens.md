# Zoom lens, 18 elements, 16 to 192 mm

- lens: US4113356A/embodiment-9
- source: US4113356A
- example: Embodiment 9, in text.md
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

| position | focal length | F-number | half field (deg) | d8 | d15 | d18 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 16 | not given | not given | 8.287 | 70.25 | 2.201 | 29.54932 |
| 2 | 55.43 | not given | not given | 53.062 | 14.815 | 12.866 | 29.56019 |
| 3 | 192 | not given | not given | 74.968 | 3.576 | 2.198 | 29.54819 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 432.916 | 3.5 | 1.78472 / 25.71 |  |
| 2 | 133.442 | 3.5 | air |  |
| 3 | 163.874 | 14 | 1.48749 / 70.15 |  |
| 4 | -211.889 | 0.2 | air |  |
| 5 | 99.31 | 14 | 1.48749 / 70.15 |  |
| 6 | -1707.74 | 0.2 | air |  |
| 7 | 61.218 | 8 | 1.48749 / 70.15 |  |
| 8 | 73.005 | d8 | air |  |
| 9 | -111.268 | 1.5 | 1.63854 / 55.38 |  |
| 10 | 40.356 | 5 | air |  |
| 11 | 502.478 | 1 | 1.63854 / 55.38 |  |
| 12 | 30.754 | 5 | air |  |
| 13 | -76.121 | 0.8 | 1.54771 / 62.83 |  |
| 14 | 24.92 | 3.5 | 1.78472 / 25.71 |  |
| 15 | 154.049 | d15 | air |  |
| 16 | -38.093 | 1.2 | 1.51633 / 64.15 |  |
| 17 | 30.077 | 2.8 | 1.53256 / 45.91 |  |
| 18 | infinity | d18 | air |  |
| 19 | 247.38 | 3.1 | 1.51633 / 64.15 |  |
| 20 | -58.53 | 0.1 | air |  |
| 21 | 92.912 | 2.6 | 1.51633 / 64.15 |  |
| 22 | -168.781 | 1.132 | air |  |
| 23 | 30.727 | 16 | 1.51633 / 64.15 |  |
| 24 | -26.889 | 1.8 | 1.788 / 47.49 |  |
| 25 | -93.127 | 0.5 | air |  |
| 26 | 29.94 | 5 | 1.51633 / 64.15 |  |
| 27 | 77.872 | 1.8 | 1.80518 / 25.43 |  |
| 28 | 20.027 | 18 | air |  |
| 29 | 65.428 | 5 | 1.51633 / 64.15 |  |
| 30 | -87.248 | 0.5 | air |  |
| 31 | 43.09 | 3 | 1.51633 / 64.15 |  |
| 32 | 147.083 | d32 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | embodiment 9 in text.md |
| f_2 | focal length | position 2 | 55.43 | mm | 0.222 | printed | embodiment 9 in text.md |
| f_3 | focal length | position 3 | 192 | mm | 0.768 | printed | embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: space 18 is printed 1.201 and 1.198 at the ends. With 2.201 and 2.198 the sum
  of the three variable spaces is the same at all positions (80.74), all three focal lengths are
  right within 0.02 percent and the image stays at one place. As printed they are 2.8 percent too
  long.
- The printed focal lengths of the five groups follow from the table: 120 (calculated 120.00), -21
  (calculated -21.00), -76.8 (calculated -76.87), 51.665 (calculated 51.67), 57.025 (calculated
  57.02) mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
