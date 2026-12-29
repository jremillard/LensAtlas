# Zoom lens, 10 elements, 36.29 to 68.12 mm, f/4.6 to 5.7

- lens: US5311361A/example-2
- source: US5311361A
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.29 to 68.12
- f_number: 4.6 to 5.7
- half_field_deg: 32.4 to 17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Small three-unit zoom lens". It has 10
elements and one aspheric surface. The focal length is 36.29 to 68.12 mm at f/4.6 to 5.7, with a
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.29 | 4.6 | 32.4 | 1.8 | 17.05 | 22.55347 |
| 2 | 49.7 | 5.2 | 23.5 | 7.28 | 9.18 | 25.13998 |
| 3 | 68.12 | 5.7 | 17 | 15.51 | 1.2 | 24.829687 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.028 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 22.948 | 6.26 | 1.56384 / 60.69 | element 2 |
| 3 | 57.153 | 0.15 | air |  |
| 4 | 26.911 | 3.12 | 1.5725 / 57.76 | element 3 |
| 5 | 47.73 | d5 | air |  |
| 6 | 237.019 | 1.22 | 1.72916 / 54.68 | element 4 |
| 7 | 15.837 | 2.57 | air |  |
| 8 | 36.328 | 1.04 | 1.7725 / 49.66 | element 5 |
| 9 | 17.272 | 2.01 | air |  |
| 10 | 17.276 | 3.04 | 1.71736 / 29.51 | element 6 |
| 11 | 40.541 | d11 | air |  |
| 12 | infinity | 1 | air | stop |
| 13 | 11.132 | 4.22 | 1.51633 / 64.15 | element 7, asphere |
| 14 | -17.786 | 0.45 | air |  |
| 15 | -14.786 | 1 | 1.78472 / 25.68 | element 8 |
| 16 | -31.111 | 5.96 | air |  |
| 17 | -78.894 | 1.86 | 1.54814 / 45.78 | element 9 |
| 18 | -21.667 | 4.03 | air |  |
| 19 | -7.697 | 1.17 | 1.7725 / 49.66 | element 10 |
| 20 | -16.218 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -1.5935E-05 | -2.8987E-07 | 6.1279E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.29 | mm | 0.145 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.55 | mm | 0.0902 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 49.7 | mm | 0.199 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 25.13 | mm | 0.101 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 68.12 | mm | 0.272 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.82 | mm | 0.0993 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
