# Zoom lens, 14 elements, 14.374 to 139.385 mm, f/3.5 to 4.48

- lens: US6631034B2/example-1
- source: US6631034B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.374 to 139.385
- f_number: 3.5 to 4.48
- half_field_deg: 38.25 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 14 elements and
5 aspheric surfaces. The focal length is 14.374 to 139.385 mm at f/3.5 to 4.48, with a half field of
38.25 to 3.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d17 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.374 | 3.496 | 38.25 | 0.97 | 10.996 | 1.099 | 19.3 | 39.076447 |
| 2 | 40.012 | 4.05 | 15.15 | 15.778 | 6.556 | 17.089 | 4.747 | 52.333103 |
| 3 | 139.385 | 4.476 | 3.1 | 40 | 1.21 | 20 | 0.958 | 49.142421 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.507 | 1.6 | 1.80518 / 25.42 | element 1 |
| 2 | 45.577 | 8.9 | 1.497 / 81.54 | element 2 |
| 3 | -600.351 | 0.11 | air |  |
| 4 | 43.186 | 5.35 | 1.48749 / 70.23 | element 3 |
| 5 | 137.297 | d5 | air |  |
| 6 | 77.493 | 0.9 | 1.7725 | element 4, asphere |
| 7 | 14.175 | 5.378 | air |  |
| 8 | -36.814 | 0.7 | 1.7725 | element 5, asphere |
| 9 | 22.348 | 0.1 | air |  |
| 10 | 18.452 | 3.85 | 1.84666 / 23.78 | element 6 |
| 11 | -149.493 | 1.277 | air |  |
| 12 | -23.224 | 0.734 | 1.6968 / 55.53 | element 7 |
| 13 | 190.053 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 23.051 | 3.65 | 1.497 / 81.54 | element 8, asphere |
| 16 | -13.952 | 0.55 | 1.80518 / 25.42 | element 9 |
| 17 | -17.908 | d17 | air |  |
| 18 | -32.173 | 1.95 | 1.84666 / 23.78 | element 10 |
| 19 | -16.991 | 0.7 | 1.7725 / 49.6 | element 11 |
| 20 | 85.334 | d20 | air |  |
| 21 | 54.213 | 7 | 1.6968 / 55.53 | element 12 |
| 22 | -28.881 | 0.7 | 1.7552 / 27.51 | element 13 |
| 23 | 213.399 | 0.1 | air |  |
| 24 | 35.509 | 7.35 | 1.497 / 81.54 | element 14, asphere |
| 25 | -27.183 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.9728E-06 | 6.5575E-08 | 3.3384E-10 | 0 |
| 8 | 0 | -1.3062E-05 | -2.5198E-07 | -3.8111E-09 | 1.2553E-11 |
| 15 | 0 | -4.9722E-05 | 6.9448E-08 | 1.9602E-10 | -6.3021E-12 |
| 24 | 0 | -1.5614E-05 | 9.3186E-09 | -1.2621E-11 | 5.0508E-14 |
| 25 | 0 | 9.7203E-06 | 4.7647E-09 | -2.3939E-11 | 1.2014E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.374 | mm | 0.0575 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.076 | mm | 0.156 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 40.012 | mm | 0.16 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 52.334 | mm | 0.209 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 139.385 | mm | 0.558 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.139 | mm | 0.197 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
