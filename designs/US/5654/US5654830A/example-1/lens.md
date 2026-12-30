# Zoom lens, 5 elements, 36.3 to 70.2 mm, f/4.2 to 8

- lens: US5654830A/example-1
- source: US5654830A
- example: Example 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.3 to 70.2
- f_number: 4.2 to 8
- half_field_deg: 30.8 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 3
aspheric surfaces. The focal length is 36.3 to 70.2 mm at f/4.2 to 8, with a half field of 30.8 to
17.15 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 36.3 | 4.2 | 30.8 | 11.9096 | 9.389629 |
| 2 | 70.2 | 8 | 17.15 | 3.6919 | 40.747638 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.1349 | 2.97 | 1.7847 / 26.3 | element 1, asphere |
| 2 | 19.6648 | 2.58 | air |  |
| 3 | 15.9031 | 1.79 | 1.52542 / 55.78 | element 2, asphere |
| 4 | 13.1042 | 1.38 | air |  |
| 5 | 30.8244 | 3.07 | 1.58913 / 61.18 | element 3 |
| 6 | -13.33 | 0.96 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -63.0842 | 2.86 | 1.58423 / 30.49 | element 4, asphere |
| 9 | -28.7502 | 5.25 | air |  |
| 10 | -12.2691 | 1.88 | 1.83481 / 42.72 | element 5 |
| 11 | -71.1426 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -1.4762E-04 | -4.2063E-07 | -1.372E-08 | 2.3318E-10 | -1.8888E-12 |
| 3 | 0 | 1.1108E-04 | -5.5473E-07 | 2.5936E-08 | -7.4807E-10 | 6.1603E-12 |
| 8 | 0 | 4.0249E-05 | -7.5828E-07 | 4.3302E-08 | -8.475E-10 | 5.8702E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.3 | mm | 0.145 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.39 | mm | 0.0376 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 70.2 | mm | 0.281 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.8 | mm | 0.163 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
