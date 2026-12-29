# Zoom lens, 10 elements, 36.27 to 68.09 mm, f/4.6 to 5.7

- lens: US5311361A/example-5
- source: US5311361A
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.27 to 68.09
- f_number: 4.6 to 5.7
- half_field_deg: 32.4 to 17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small three-unit zoom lens". It has 10
elements and one aspheric surface. The focal length is 36.27 to 68.09 mm at f/4.6 to 5.7, with a
half field of 32.4 to 17 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 36.27 | 4.6 | 32.4 | 1.8 | 14.84 | 3.33 | 22.278618 |
| 2 | 49.64 | 5.2 | 23.5 | 7.61 | 9.34 | 1 | 24.626273 |
| 3 | 68.09 | 5.7 | 17 | 15.48 | 1.2 | 1 | 24.621983 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.635 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 22.604 | 6.28 | 1.56384 / 60.69 | element 2 |
| 3 | 57.485 | 0.15 | air |  |
| 4 | 26.769 | 3.13 | 1.5725 / 57.76 | element 3 |
| 5 | 45.93 | d5 | air |  |
| 6 | 229.8 | 1.22 | 1.72916 / 54.68 | element 4 |
| 7 | 15.86 | 2.57 | air |  |
| 8 | 36.565 | 1.04 | 1.7725 / 49.66 | element 5 |
| 9 | 17.402 | 2.01 | air |  |
| 10 | 17.355 | 3.04 | 1.72825 / 28.46 | element 6 |
| 11 | 39.915 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 11.096 | 4.23 | 1.51633 / 64.15 | element 7, asphere |
| 14 | -17.848 | 0.46 | air |  |
| 15 | -14.841 | 1 | 1.78472 / 25.68 | element 8 |
| 16 | -30.563 | 5.98 | air |  |
| 17 | -69.613 | 1.87 | 1.54814 / 45.78 | element 9 |
| 18 | -22.552 | 4.03 | air |  |
| 19 | -7.63 | 1.17 | 1.7725 / 49.66 | element 10 |
| 20 | -15.576 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -1.7903E-05 | -2.2687E-07 | 5.2715E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.27 | mm | 0.145 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.28 | mm | 0.0891 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 49.64 | mm | 0.199 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.63 | mm | 0.0985 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 68.09 | mm | 0.272 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.62 | mm | 0.0985 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
