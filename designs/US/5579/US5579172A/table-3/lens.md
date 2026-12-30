# Zoom lens, 23 elements, 8.75 to 127 mm, f/1.72 to 2.14

- lens: US5579172A/table-3
- source: US5579172A
- example: Table 3 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 127
- f_number: 1.72 to 2.14
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 23 elements and 1
aspheric surface. The focal length is 8.75 to 127 mm at f/1.72 to 2.14. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d8 | d16 | d19 | d39 |
|---|---|---|---|---|---|---|
| 1 | 8.75 | 1.72 | 0.4287 | 48.0608 | 5.026 | 2.02 |
| 2 | 40 | 1.9185411124 | 34.0411 | 9.5394 | 9.9351 | 2.02 |
| 3 | 127 | 2.14 | 45.235 | 3.9992 | 4.2814 | 2.02 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -463.573 | 1.9 | 1.84666 / 23.8 | element 1 |
| 2 | 169.459 | 2.92 | air | asphere |
| 3 | 173.949 | 9.4 | 1.43875 / 95 | element 2 |
| 4 | -153.059 | 6.6 | air |  |
| 5 | 100.473 | 8.7 | 1.49782 / 82.6 | element 3 |
| 6 | -426.442 | 0.1 | air |  |
| 7 | 58.402 | 7.4 | 1.7481 / 52.3 | element 4 |
| 8 | 208.448 | d8 | air |  |
| 9 | 46.891 | 0.9 | 1.90265 / 35.8 | element 5 |
| 10 | 11.997 | 6 | air |  |
| 11 | -44.559 | 0.9 | 1.7481 / 52.3 | element 6 |
| 12 | 44.192 | 0.1 | air |  |
| 13 | 20.361 | 6.5 | 1.6175 / 30.8 | element 7 |
| 14 | -15.272 | 0.9 | 1.80411 / 46.4 | element 8 |
| 15 | 50.617 | 2.2 | 1.86074 / 23 | element 9 |
| 16 | 24916.973 | d16 | air |  |
| 17 | -24.915 | 0.9 | 1.7481 / 52.3 | element 10 |
| 18 | 54.346 | 2.7 | 1.86074 / 23 | element 11 |
| 19 | -400.129 | d19 | air |  |
| 20 | -68.073 | 3.6 | 1.4645 / 65.8 | element 12 |
| 21 | -27.589 | 0.1 | air |  |
| 22 | 52.986 | 5.4 | 1.48749 / 70.2 | element 13 |
| 23 | -88.727 | 0.1 | air |  |
| 24 | 65.278 | 7.1 | 1.50137 / 56.5 | element 14 |
| 25 | -39.536 | 1.2 | 1.86994 / 39.8 | element 15 |
| 26 | -175.382 | 36.3 | air |  |
| 27 | 45.758 | 6 | 1.4645 / 65.8 | element 16 |
| 28 | -56.878 | 0.7 | air |  |
| 29 | -71.071 | 1 | 1.86994 / 39.8 | element 17 |
| 30 | 32.743 | 7.3 | 1.48749 / 70.2 | element 18 |
| 31 | -42.526 | 0.1 | air |  |
| 32 | 157.576 | 5.4 | 1.53172 / 49.1 | element 19 |
| 33 | -29.546 | 1 | 1.86994 / 39.8 | element 20 |
| 34 | -130.985 | 0.1 | air |  |
| 35 | 29.193 | 4.4 | 1.48749 / 70.2 | element 21 |
| 36 | 396.494 | 10 | air |  |
| 37 | infinity | 30 | 1.60342 / 38.1 | element 22 |
| 38 | infinity | 16.2 | 1.5168 / 64.1 | element 23 |
| 39 | infinity | d39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.6502E-07 | -5.7039E-12 | 1.088E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.02 | mm | 0.0525 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | Table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.02 | mm | 0.24 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 127 | mm | 0.508 | printed | Table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.02 | mm | 0.762 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed departure of the asphere from its sphere, 0.267 mm at h = 35.15 mm, follows from the
  printed terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
