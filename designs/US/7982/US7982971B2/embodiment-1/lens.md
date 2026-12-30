# Zoom lens, 17 elements, 4.60 to 64.40 mm, f/1.60

- lens: US7982971B2/embodiment-1
- source: US7982971B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.60 to 64.40
- f_number: 1.60
- half_field_deg: 33.11 to 2.67
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 17 elements with spherical surfaces only. The focal length is 4.60 to
64.40 mm at f/1.60, with a half field of 33.11 to 2.67 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 20 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d19 |
|---|---|---|---|---|---|---|
| 1 | 4.60 | 1.60 | 33.11 | 0.98 | 47.04 | 1.68 |
| 2 | 23.00 | 1.60 | 7.43 | 36.39 | 7.92 | 5.39 |
| 3 | 64.40 | 1.60 | 2.67 | 46.42 | 3.50 | -0.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -280.52378 | 2.2 | 1.84666 / 23.78 | element 1 |
| 2 | 95.72186 | 5.37139 | air |  |
| 3 | 129.29033 | 10.08155 | 1.48749 / 70.23 | element 2 |
| 4 | -129.29033 | 6.06658 | air |  |
| 5 | 136.82598 | 8.38271 | 1.651597 / 58.55 | element 3 |
| 6 | -177.38635 | 0.2 | air |  |
| 7 | 49.19551 | 5.38151 | 1.772499 / 49.6 | element 4 |
| 8 | 114.97449 | d8 | air |  |
| 9 | 84.41111 | 0.8 | 1.882997 / 40.76 | element 5 |
| 10 | 11.33433 | 5.21397 | air |  |
| 11 | -43.1395 | 0.7 | 1.882997 / 40.76 | element 6 |
| 12 | 54.90768 | 1.41261 | air |  |
| 13 | 25.48191 | 3.88495 | 1.84666 / 23.78 | element 7 |
| 14 | -46.51763 | 0.19984 | air |  |
| 15 | -86.13469 | 0.7 | 1.834807 / 42.72 | element 8 |
| 16 | 74.51812 | d16 | air |  |
| 17 | -24.76433 | 0.6 | 1.834 / 37.16 | element 9 |
| 18 | 42.27023 | 1.8016 | 1.92286 / 18.9 | element 10 |
| 19 | -318.79066 | d19 | air |  |
| 20 | infinity | 3.09512 | air | stop |
| 21 | 6259.58361 | 3.60207 | 1.698947 / 30.13 | element 11 |
| 22 | -21.74167 | 1.51333 | air |  |
| 23 | -169.043 | 5.21654 | 1.548141 / 45.79 | element 12 |
| 24 | -12.79678 | 0.75 | 1.882997 / 40.76 | element 13 |
| 25 | -1196.00951 | 3.50013 | air |  |
| 26 | 25.88573 | 5.40539 | 1.518229 / 58.9 | element 14 |
| 27 | -62.86568 | 17.47813 | air |  |
| 28 | 120.462 | 0.525 | 1.84666 / 23.78 | element 15 |
| 29 | 18.14901 | 1.38902 | air |  |
| 30 | 22.95995 | 4.8356 | 1.518229 / 58.9 | element 16 |
| 31 | -33.70951 | 0.19994 | air |  |
| 32 | 19.28181 | 5.23666 | 1.48749 / 70.23 | element 17 |
| 33 | -130.19637 | 4.725 | air |  |
| 34 | infinity | 21 | 1.701536 / 41.24 |  |
| 35 | infinity | 6.75 | 1.51633 / 64.14 |  |
| 36 | infinity | 5.70 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.60 | mm | 0.0184 | printed | table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.70 | mm | 0.02 | printed | table 1 in text.md |
| f_2 | focal length | position 2 | 23.00 | mm | 0.092 | printed | table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.70 | mm | 0.02 | printed | table 1 in text.md |
| f_3 | focal length | position 3 | 64.40 | mm | 0.258 | printed | table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.70 | mm | 0.0227 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
