# Zoom lens, 13 elements, 5.43 to 15.51 mm, f/2.06 to 2.87

- lens: US10288853B2/example-2
- source: US10288853B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.43 to 15.51
- f_number: 2.06 to 2.87
- half_field_deg: 41 to 16.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens and image pickup device". It has 13
elements and 7 aspheric surfaces. The focal length is 5.43 to 15.51 mm at f/2.06 to 2.87, with a
half field of 41 to 16.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d11 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.43 | 2.06 | 41 | 0.807 | 7.072 | 8.51 | 2.405 | 3.11 |
| 2 | 9.15 | 2.47 | 27.3 | 4.719 | 3.16 | 5.872 | 3.852 | 4.296 |
| 3 | 15.51 | 2.87 | 16.9 | 7.179 | 0.7 | 2.324 | 4.161 | 7.535 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.053 | 1.05 | 1.84666 / 23.7 | element 1 |
| 2 | 14.445 | 0.01 | 1.5141 / 42.6 | element 2 |
| 3 | 14.445 | 4.987 | 1.8042 / 46.5 | element 3 |
| 4 | 87.677 | d4 | air |  |
| 5 | 55829.22 | 0.8 | 1.8208 / 42.7 | element 4, asphere |
| 6 | 6.393 | 4.066 | air | asphere |
| 7 | -7 | 0.6 | 1.6935 / 50.8 | element 5 |
| 8 | -14.364 | 0.15 | air |  |
| 9 | 364.616 | 1.458 | 1.94595 / 18 | element 6 |
| 10 | -26.775 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 9.474 | 1.52 | 1.83441 / 37.2 | element 7, asphere |
| 13 | 98.311 | 0.548 | air | asphere |
| 14 | 15.935 | 0.7 | 1.82115 / 24 | element 8, asphere |
| 15 | 7.242 | 0.01 | 1.5141 / 42.6 | element 9 |
| 16 | 7.242 | 3.223 | 1.497 / 81.6 | element 10 |
| 17 | -8.906 | 0.15 | air |  |
| 18 | 20.415 | 0.605 | 1.8061 / 33.2 | element 11 |
| 19 | 6.871 | d19 | air |  |
| 20 | 20.378 | 1.974 | 1.497 / 81.6 | element 12 |
| 21 | -24.821 | d21 | air |  |
| 22 | -65.295 | 2 | 1.53048 / 55.7 | element 13, asphere |
| 23 | infinity | 0.978 | air | asphere |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 27 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | -2.331E-04 | 1.6311E-05 | -3.4818E-07 | 4.1226E-09 | -2.1398E-11 |
| 6 | -2.3969 | 5.8727E-04 | 1.6811E-07 | 1.295E-06 | -5.4726E-08 | 1.5063E-09 |
| 12 | 0.14509 | 1.9895E-04 | 2.2269E-05 | 9.6743E-07 | -4.7256E-08 | 1.0478E-09 |
| 13 | -0.28528 | 7.1103E-04 | 5.9298E-05 | -1.8374E-07 | 9.1071E-09 | -6.7919E-10 |
| 14 | -1.6796 | -4.4957E-05 | 3.8567E-05 | -2.1349E-06 | 7.8269E-08 | -1.9355E-09 |
| 22 | 0 | 4.3694E-04 | -3.161E-05 | -2.2817E-08 | 1.0276E-08 | -4.1755E-10 |
| 23 | 0 | 8.6243E-04 | -8.066E-05 | 9.5397E-07 | -1.5346E-08 | 3.8165E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.43 | mm | 0.0217 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.15 | mm | 0.0366 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 15.51 | mm | 0.062 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks it (S).
