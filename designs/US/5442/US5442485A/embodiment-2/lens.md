# Zoom lens, 18 elements, 29.379 to 131.19 mm, f/4.65 to 5.8

- lens: US5442485A/embodiment-2
- source: US5442485A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.379 to 131.19
- f_number: 4.65 to 5.8
- half_field_deg: 36.36 to 9.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 18 elements and
one aspheric surface. The focal length is 29.379 to 131.19 mm at f/4.65 to 5.8, with a half field of
36.36 to 9.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 | d24 | d34 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 29.379 | 4.65 | 36.36 | 0.904 | 17.919 | 12.485 | 4.254 | 0.5 | 40.09028 |
| 2 | 62.547 | 5.1 | 19.08 | 12.947 | 9.914 | 5.589 | 2.808 | 23.35 | 40.087975 |
| 3 | 131.19 | 5.8 | 9.36 | 28.936 | 4.254 | 1 | 1 | 43.658 | 40.083883 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.723 | 1.1 | 1.80518 / 25.43 | element 1 |
| 2 | 80.0883 | 0.875 | air |  |
| 3 | 82.0747 | 6.77 | 1.6583 / 57.33 | element 2 |
| 4 | -324.0446 | 0.12 | air |  |
| 5 | 47.7426 | 5.03 | 1.497 / 81.61 | element 3 |
| 6 | 145.029 | d6 | air |  |
| 7 | 157.8783 | 1.1 | 1.834 / 37.16 | element 4 |
| 8 | 20.4671 | 4.356 | air |  |
| 9 | 386.5166 | 1.1 | 1.83481 / 42.72 | element 5 |
| 10 | 40.9515 | 0.15 | air |  |
| 11 | 29.4046 | 3.85 | 1.84666 / 23.78 | element 6 |
| 12 | 466.889 | 0.626 | air |  |
| 13 | -123.6235 | 1.1 | 1.713 / 53.84 | element 7 |
| 14 | 76.4405 | d14 | air |  |
| 15 | -18.9412 | 1.1 | 1.58267 / 46.33 | element 8 |
| 16 | 53.6212 | 2.35 | 1.80518 / 25.43 | element 9 |
| 17 | -42.614 | 1.65 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 61.813 | 3.09 | 1.6516 / 58.52 | element 10 |
| 20 | -160.6582 | 0.12 | air |  |
| 21 | 31.2118 | 5.75 | 1.51728 / 69.56 | element 11 |
| 22 | -38.3783 | 0.415 | air |  |
| 23 | -32.4559 | 1.85 | 1.80518 / 25.43 | element 12 |
| 24 | 1340.8548 | d24 | air |  |
| 25 | 35.0487 | 4.6 | 1.51823 / 58.96 | element 13 |
| 26 | -53.95 | 0.25 | air |  |
| 27 | 36.9032 | 1.25 | 1.81554 / 44.36 | element 14 |
| 28 | 17.7022 | 0.824 | air |  |
| 29 | 22.7912 | 4 | 1.56873 / 63.16 | element 15 |
| 30 | -581.2026 | 0.75 | air |  |
| 31 | -97.2185 | 5.6 | 1.60342 / 38.01 | element 16 |
| 32 | -22.0949 | 0.25 | air |  |
| 33 | -22.4114 | 1.35 | 1.81554 / 44.36 | element 17, asphere |
| 34 | 149.385 | d34 | air |  |
| 35 | 153.1605 | 2.5 | 1.84666 / 23.88 | element 18 |
| 36 | 199.7634 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 33 | 0 | -1.3504E-05 | 5.3136E-10 | 7.6594E-11 | -5.5306E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.379 | mm | 0.118 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 62.547 | mm | 0.25 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 131.19 | mm | 0.525 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
