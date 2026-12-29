# Zoom lens, 10 elements, 39 to 145 mm, f/3.8 to 10.1

- lens: US5777799A/example-2
- source: US5777799A
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 145
- f_number: 3.8 to 10.1
- half_field_deg: 28.58 to 8.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-lens-group zoom lens system having a
zoom ratio exceeding 3.5". It has 10 elements and 3 aspheric surfaces. The focal length is 39 to 145
mm at f/3.8 to 10.1, with a half field of 28.58 to 8.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 39 | 3.8 | 28.58 | 4.02 | 17.32 | 9.482624 |
| 2 | 72.87 | 5.8 | 16.225 | 17.89 | 8.42 | 30.190708 |
| 3 | 145 | 10.1 | 8.4 | 25.52 | 1.9 | 74.578477 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -67.092 | 1.2 | 1.834 / 37.17 | element 1 |
| 2 | 25.741 | 3.3 | 1.54814 / 45.78 | element 2 |
| 3 | -63.08 | 0.2 | air |  |
| 4 | 25.642 | 3.8 | 1.51742 / 52.42 | element 3 |
| 5 | -92.552 | d5 | air |  |
| 6 | infinity | 1.5 | air | stop |
| 7 | -16.418 | 1.2 | 1.7725 / 49.6 | element 4 |
| 8 | 18.249 | 4 | 1.72825 / 28.46 | element 5 |
| 9 | -23.817 | 0.2 | air |  |
| 10 | 71.095 | 3.73 | 1.56384 / 60.7 | element 6 |
| 11 | -16.579 | 0.99 | air | asphere |
| 12 | -14.267 | 1.2 | 1.80518 / 25.43 | element 7 |
| 13 | 73.82 | 4.09 | 1.6968 / 55.53 | element 8 |
| 14 | -14.288 | d14 | air |  |
| 15 | -65.77 | 3.85 | 1.80518 / 25.43 | element 9, asphere |
| 16 | -24.688 | 2.88 | air |  |
| 17 | -13.055 | 1.85 | 1.72916 / 54.68 | element 10, asphere |
| 18 | 97.231 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.1756 | 4.4488E-05 | 1.5494E-08 | 8.7485E-11 | 1.7197E-11 |
| 15 | 0.574 | 1.1289E-05 | -1.3526E-07 | 1.2966E-09 | 0 |
| 17 | -0.8667 | -3.2728E-06 | 2.1171E-07 | -2.0749E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.48 | mm | 0.0379 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 72.87 | mm | 0.291 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.16 | mm | 0.121 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 145 | mm | 0.58 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.61 | mm | 0.298 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
