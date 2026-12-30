# Zoom lens, 16 elements, 10.29 to 23.39 mm, f/3.6 to 4.6

- lens: US8169718B2/embodiment-2
- source: US8169718B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.29 to 23.39
- f_number: 3.6 to 4.6
- half_field_deg: 55.68 to 31.44
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Wide-angle zoom lens". It has 16 elements and 4
aspheric surfaces. The focal length is 10.29 to 23.39 mm at f/3.6 to 4.6, with a half field of 55.68
to 31.44 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d17 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 10.29 | 3.6 | 55.68 | 22.0922 | 0.9588 | 10.8553 | 38.912982 |
| 2 | 15.6 | 4.15 | 42.855 | 11.2672 | 7.5245 | 5.8392 | 46.249808 |
| 3 | 23.39 | 4.6 | 31.44 | 4.7266 | 14.2504 | 0.8 | 58.821136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.2835 | 3 | 1.7433 / 49.22 | element 1, asphere |
| 2 | 13.3 | 17.0621 | air | asphere |
| 3 | -375.8017 | 1.1 | 1.83481 / 42.72 | element 2 |
| 4 | 26.2992 | 0.25 | 1.5146 / 49.96 | element 3 |
| 5 | 31.3128 | 0.8586 | air | asphere |
| 6 | 19.4744 | 4.218 | 1.69895 / 30.05 | element 4 |
| 7 | 44.8215 | d7 | air |  |
| 8 | infinity | 1.6811 | air | stop |
| 9 | -69.6742 | 2.4945 | 1.68893 / 31.16 | element 5 |
| 10 | -13.8558 | 0.8 | 1.883 / 40.8 | element 6 |
| 11 | -37.5514 | 0.15 | air |  |
| 12 | 33.6029 | 3.7863 | 1.58913 / 61.25 | element 7 |
| 13 | -14.1772 | 0.8 | 1.8061 / 33.27 | element 8 |
| 14 | -28.4616 | d14 | air |  |
| 15 | -31.0253 | 0.8 | 1.8042 / 46.5 | element 9 |
| 16 | 23.9527 | 2.5703 | 1.92286 / 20.88 | element 10 |
| 17 | 237.9034 | d17 | air |  |
| 18 | 41.0664 | 4.5125 | 1.497 / 81.61 | element 11 |
| 19 | -35.8367 | 0.15 | air |  |
| 20 | 49.9837 | 0.9 | 1.90366 / 31.31 | element 12 |
| 21 | 17.1665 | 11.7603 | 1.497 / 81.61 | element 13 |
| 22 | -14.5 | 1.1 | 1.90366 / 31.31 | element 14 |
| 23 | -21.0822 | 0.2 | air |  |
| 24 | -50.4122 | 0.2 | 1.5146 / 49.96 | element 15, asphere |
| 25 | -44.1195 | 1.8 | 1.834 / 37.34 | element 16 |
| 26 | -53.8351 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -30.8682 | 1.47706E-05 | -2.6037E-08 | 3.77473E-11 | -3.00023E-14 | 1.07463E-17 |
| 2 | -1.240297 | 2.07897E-05 | 2.98769E-08 | 2.67684E-10 | -1.63367E-12 | 3.72598E-15 |
| 5 | 2.187192 | 3.13924E-05 | -2.02309E-07 | 1.58321E-09 | -7.33956E-12 | 1.39279E-14 |
| 24 | -0.780042 | -9.42956E-06 | 1.41825E-08 | 2.44817E-11 | 1.945E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.29 | mm | 0.0412 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 15.6 | mm | 0.0624 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 23.39 | mm | 0.0936 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
