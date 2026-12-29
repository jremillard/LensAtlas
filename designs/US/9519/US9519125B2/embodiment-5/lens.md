# Zoom lens, 9 elements, 4.46 to 41.81 mm, f/3.21 to 6.44

- lens: US9519125B2/embodiment-5
- source: US9519125B2
- example: Embodiment 5, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.46 to 41.81
- f_number: 3.21 to 6.44
- half_field_deg: 41.53 to 5.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing apparatus
having the same". It has 9 elements and 6 aspheric surfaces. The focal length is 4.46 to 41.81 mm at
f/3.21 to 6.44, with a half field of 41.53 to 5.4 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.46 | 3.21 | 41.53 | 0.74 | 13.63 | 3.35 | 3.64 |
| 2 | 15.59 | 5.29 | 14.22 | 8.77 | 4.71 | 11.43 | 2.96 |
| 3 | 41.81 | 6.44 | 5.4 | 17.62 | 0.5 | 15.6 | 2.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.292 | 0.68 | 2.001 / 29.13 | element 1 |
| 2 | 12.161 | 3.2 | 1.6968 / 55.46 | element 2 |
| 3 | 252.159 | d3 | air |  |
| 4 | -86.956 | 0.5 | 1.8061 / 40.73 | element 3 |
| 5 | 5.429 | 2 | air |  |
| 6 | 23.553 | 0.66 | 1.5312 / 56.51 | element 4, asphere |
| 7 | 8.671 | 0.1 | air | asphere |
| 8 | 8.243 | 1.23 | 2.1021 / 16.77 | element 5 |
| 9 | 13.234 | d9 | air |  |
| 10 | 5.072 | 1.92 | 1.5892 / 60.62 | element 6, asphere |
| 11 | -13.443 | 0.12 | air | asphere |
| 12 | 6.427 | 1.2 | 1.8061 / 33.27 | element 7 |
| 13 | -17.825 | 0.36 | 1.8052 / 25.46 | element 8 |
| 14 | 3.411 | d14 | air |  |
| 15 | 32.961 | 1.72 | 1.5312 / 56.51 | element 9, asphere |
| 16 | -13.652 | d16 | air | asphere |
| 17 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 23.16597 | -1.79845E-03 | 8.88597E-05 | -2.84253E-06 | 3.9103E-08 |
| 7 | 0.93655 | -2.20077E-03 | 1.12369E-04 | -4.34248E-06 | 6.98431E-08 |
| 10 | -0.68085 | -3.88143E-04 | -1.66182E-05 | 3.00298E-06 | 0 |
| 11 | -9.14387 | -8.20471E-06 | 1.84169E-05 | -8.33389E-06 | 1.54209E-06 |
| 15 | 9.43049 | 1.1065E-03 | -1.15778E-04 | 5.13457E-06 | -1.05355E-07 |
| 16 | 0.36135 | 1.6649E-03 | -1.55401E-04 | 6.10836E-06 | -1.09916E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.46 | mm | 0.0178 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 15.59 | mm | 0.0624 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 41.81 | mm | 0.167 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
