# Zoom lens, 7 elements, 4.8 to 13.429 mm, f/2.895 to 5.12

- lens: US8699145B2/example-2
- source: US8699145B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 13.429
- f_number: 2.895 to 5.12
- half_field_deg: 29.81 to 11.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Optical Logic Inc. from the patent "Zoom lens". It has 7 elements and 8 aspheric
surfaces. The focal length is 4.8 to 13.429 mm at f/2.895 to 5.12, with a half field of 29.81 to
11.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.895 | 29.81 | 1.1 | 8.74 | 2.3 |
| 2 | 8.915 | 3.976 | 17.14 | 2.96 | 3.133 | 6.047 |
| 3 | 13.429 | 5.12 | 11.57 | 1.096 | 1.395 | 9.649 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.28 | 1.8 | 1.618 / 63.4 | element 1, asphere |
| 2 | -54.867 | 0.8 | 1.51823 / 58.9 | element 2 |
| 3 | 12.045 | 1.7 | air |  |
| 4 | infinity | 7.5 | 1.713 / 53.9 |  |
| 5 | infinity | d5 | air |  |
| 6 | 17.861 | 1.15 | 1.585 / 29 | element 3, asphere |
| 7 | -27.662 | 0.46 | air | asphere |
| 8 | -5.367 | 0.58 | 1.48749 / 70.4 | element 4 |
| 9 | 13.458 | d9 | air |  |
| 10 | infinity | 0.13 | air | stop |
| 11 | 2.989 | 1.84 | 1.497 / 81.6 | element 5, asphere |
| 12 | -11.293 | 0.06 | air |  |
| 13 | 6.53 | 0.6 | 1.6142 / 26 | element 6, asphere |
| 14 | 3.251 | d14 | air | asphere |
| 15 | -15.302 | 0.8 | 1.585 / 29 | element 7, asphere |
| 16 | -12.077 | 0.37 | air | asphere |
| 17 | infinity | 0.368 | 1.51633 / 64.1 |  |
| 18 | infinity | 5.1818 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 27.14798 | 1.24839E-04 | -7.767869E-07 | 4.496668E-09 | 4.070339E-11 | 0 | 0 | 0 |
| 6 | -26.61163 | -1.129382E-03 | -1.096657E-04 | -6.526982E-07 | 8.896087E-07 | 6.390252E-08 | -4.842119E-09 | 0 |
| 7 | 86.33918 | -2.319369E-03 | -8.553969E-05 | 7.114406E-06 | 1.484657E-06 | 0 | 0 | 0 |
| 11 | -0.7647182 | 1.669716E-03 | -1.685006E-05 | 0 | 0 | 0 | 0 | 0 |
| 13 | -2.390824 | -1.466771E-04 | 7.441145E-06 | -3.835669E-06 | -4.478852E-06 | 0 | 0 | 0 |
| 14 | 0.8981109 | 2.403249E-03 | 4.322386E-04 | -3.835845E-05 | 8.110285E-06 | 8.081794E-06 | 5.119148E-07 | -1.305499E-06 |
| 15 | -193.9775 | -1.544973E-03 | 4.456419E-04 | 0 | 0 | 0 | 0 | 0 |
| 16 | -97.44186 | -2.345827E-03 | 4.366303E-04 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.0192 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 8.915 | mm | 0.0357 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 13.429 | mm | 0.0537 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.1818 | mm | 0.03 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5.1818 | mm | 0.03 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5.1818 | mm | 0.03 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
