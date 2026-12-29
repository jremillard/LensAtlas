# Zoom lens, 12 elements, 14.36 to 140.499 mm, f/3.58 to 4.63

- lens: US6483648B1/example-2
- source: US6483648B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.36 to 140.499
- f_number: 3.58 to 4.63
- half_field_deg: 35.9 to 4.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 14.36 to 140.499 mm at f/3.58 to 4.63, with a half field of
35.9 to 4.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.36 | 3.583 | 35.9 | 1.2 | 23.4 | 1.389 | 21.085 | 34.47244 |
| 2 | 45.501 | 3.936 | 12.6 | 21.663 | 8.012 | 11.694 | 13.246 | 47.673679 |
| 3 | 140.499 | 4.626 | 4.05 | 35 | 1.122 | 41.595 | 0.1 | 48.939911 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.952 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 48.267 | 8.6 | 1.60311 / 60.64 | element 2 |
| 3 | -472.579 | 0.177 | air |  |
| 4 | 41.087 | 5 | 1.497 / 81.54 | element 3 |
| 5 | 191.554 | d5 | air |  |
| 6 | 162.811 | 0.85 | 1.801 / 34.97 | element 4, asphere |
| 7 | 16.166 | 5.378 | air |  |
| 8 | -30.36 | 0.85 | 1.70154 / 41.24 | element 5, asphere |
| 9 | 20.369 | 0.1 | air |  |
| 10 | 21.075 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -25.65 | 0.622 | air |  |
| 12 | -19.42 | 0.75 | 1.741 / 52.64 | element 7 |
| 13 | 102.719 | d13 | air |  |
| 14 | infinity | 0.85 | air | stop |
| 15 | 21.768 | 3.75 | 1.48749 / 70.23 | element 8, asphere |
| 16 | -29.026 | d16 | air |  |
| 17 | -50.167 | 0.8 | 1.7725 / 49.6 | element 9 |
| 18 | 227.025 | d18 | air |  |
| 19 | 40.619 | 4.98 | 1.497 / 81.54 | element 10 |
| 20 | -26.501 | 0.7 | 1.80518 / 25.42 | element 11 |
| 21 | -95.736 | 0.142 | air |  |
| 22 | 80.181 | 3.39 | 1.60311 / 60.64 | element 12, asphere |
| 23 | -46.877 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.2942E-05 | 3.8064E-09 | 1.2125E-10 | 0 |
| 8 | 0 | -1.0616E-05 | -7.6137E-08 | -6.0911E-10 | 9.2537E-12 |
| 15 | 0 | -2.6708E-05 | -1.8778E-08 | 2.8164E-10 | -2.7393E-12 |
| 22 | 0 | 2.9174E-06 | -5.7765E-08 | 2.4722E-10 | -1.26781E-13 |
| 23 | 0 | 1.4258E-05 | -5.4401E-08 | 1.996E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.36 | mm | 0.0574 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 34.473 | mm | 0.138 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 45.501 | mm | 0.182 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 47.674 | mm | 0.191 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 140.499 | mm | 0.562 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 48.942 | mm | 0.196 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
