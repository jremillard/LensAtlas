# Zoom lens, 20 elements, 36 to 342 mm, f/4 to 5.6

- lens: US4896950A/example-2
- source: US4896950A
- example: Example 2 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 342
- f_number: 4 to 5.6
- half_field_deg: 31 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of high power varying ratio". It
has 20 elements with spherical surfaces only. The focal length is 36 to 342 mm at f/4 to 5.6, with a
half field of 31 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d15 | d27 | d30 | d38 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4 | 31 | 1.48 | 60 | 8.29 | 5.83 | 41.21 | 45.32951 |
| 2 | 107.54 | not given | not given | 36.19 | 25.77 | 8.17 | 32.71 | 35.76 | 45.36827 |
| 3 | 342 | 5.6 | 3.6 | 64.58 | 2.28 | 5.98 | 54.7 | 28.88 | 45.38846 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.16 | 3.2 | 1.80518 / 25.4 | element 1 |
| 2 | 73.54 | 9 | 1.43387 / 95.1 | element 2 |
| 3 | -1022 | 0.15 | air |  |
| 4 | 68.03 | 6 | 1.497 / 81.6 | element 3 |
| 5 | 213.51 | d5 | air |  |
| 6 | 159.06 | 2.01 | 1.883 / 40.8 | element 4 |
| 7 | 24.77 | 8.86 | air |  |
| 8 | -79.05 | 1.2 | 1.883 / 40.8 | element 5 |
| 9 | 57 | 3 | 1.80518 / 25.4 | element 6 |
| 10 | 162.2 | 0.2 | air |  |
| 11 | 46.13 | 7.54 | 1.84666 / 23.9 | element 7 |
| 12 | -58.03 | 1.97 | air |  |
| 13 | -41.38 | 1.38 | 1.883 / 40.8 | element 8 |
| 14 | 235.52 | d14 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 104.1 | 3.82 | 1.50137 / 56.4 | element 9 |
| 17 | -130.15 | 0.1 | air |  |
| 18 | 67.82 | 4.02 | 1.49388 / 66.1 | element 10 |
| 19 | 642.03 | 0.1 | air |  |
| 20 | 46.09 | 5.03 | 1.48749 / 70.2 | element 11 |
| 21 | 196.18 | 0.99 | air |  |
| 22 | 156.76 | 3.95 | 1.84666 / 23.9 | element 12 |
| 23 | 37.2 | 2.96 | air |  |
| 24 | 147.16 | 3.95 | 1.51118 / 51 | element 13 |
| 25 | -130 | 0.1 | air |  |
| 26 | 72.72 | 3.95 | 1.51118 / 51 | element 14 |
| 27 | -453.14 | d27 | air |  |
| 28 | -95.44 | 2.38 | 1.883 / 40.8 | element 15 |
| 29 | 55.37 | 3.08 | 1.80518 / 25.4 | element 16 |
| 30 | -4130.87 | d30 | air |  |
| 31 | 1085.72 | 6.65 | 1.50657 / 62 | element 17 |
| 32 | -39.65 | 0.1 | air |  |
| 33 | 87.24 | 5.63 | 1.51118 / 51 | element 18 |
| 34 | -144.28 | 3.07 | air |  |
| 35 | -43.88 | 2.56 | 1.8061 / 40.9 | element 19 |
| 36 | 78.73 | 0.1 | air |  |
| 37 | 165.82 | 4.5 | 1.51633 / 64.1 | element 20 |
| 38 | -80.25 | d38 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 342 | mm | 1.37 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focal lengths and the focal lengths of the five groups are from table 2 of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
