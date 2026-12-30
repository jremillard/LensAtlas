# Zoom lens, 17 elements, 6.01 to 104.91 mm, f/2.88 to 4.6

- lens: US7206137B2/table-7
- source: US7206137B2
- example: Table 7, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.01 to 104.91
- f_number: 2.88 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Photo Imaging, Inc. from the patent "Taking optical system and image
sensing apparatus". It has 17 elements and 5 aspheric surfaces. The focal length is 6.01 to 104.91
mm at f/2.88 to 4.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 6.01 | 2.88 | not given | 1 | 20.922 | 3.691 | 4.45 |
| 2 | 25.11 | 4 | not given | 22.821 | 6.389 | 6.824 | 13.848 |
| 3 | 104.91 | 4.6 | not given | 42.652 | 1.5 | 23.722 | 4.551 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.953 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 36.545 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 36.545 | 5.184 | 1.497 / 81.61 | element 3 |
| 4 | -421.145 | 0.1 | air |  |
| 5 | 42.19 | 2.525 | 1.62041 / 60.34 | element 4 |
| 6 | 74.796 | d6 | air |  |
| 7 | 23.801 | 1.1 | 1.883 / 40.79 | element 5 |
| 8 | 9.396 | 4.963 | air |  |
| 9 | -148.533 | 0.8 | 1.67003 / 47.2 | element 6 |
| 10 | 7.727 | 0.01 | 1.514 / 42.83 | element 7 |
| 11 | 7.727 | 3.384 | 1.84666 / 23.78 | element 8 |
| 12 | 46.614 | 2.508 | air |  |
| 13 | -10.799 | 0.8 | 1.72916 / 54.67 | element 9 |
| 14 | -50.197 | d14 | air |  |
| 15 | infinity | 2 | air | stop |
| 16 | 8.393 | 3.256 | 1.58913 / 61.25 | element 10, asphere |
| 17 | -47.186 | 0.6 | air |  |
| 18 | 89.88 | 0.8 | 1.8061 / 33.27 | element 11 |
| 19 | 9.296 | 1.098 | air |  |
| 20 | 11.264 | 2.646 | 1.497 / 81.61 | element 12 |
| 21 | -37.064 | 1.075 | air |  |
| 22 | 253.863 | 1.621 | 1.53048 / 55.72 | element 13, asphere |
| 23 | 221.963 | d23 | air | asphere |
| 24 | 18.159 | 2.508 | 1.497 / 81.61 | element 14 |
| 25 | 62.579 | 0.01 | 1.514 / 42.83 | element 15 |
| 26 | 62.579 | 1.491 | 1.67003 / 47.2 | element 16 |
| 27 | 44.935 | d27 | air |  |
| 28 | -19.088 | 1.787 | 1.53048 / 55.72 | element 17, asphere |
| 29 | -14.198 | 1 | air | asphere |
| 30 | infinity | 3.5 | 1.51633 / 64.14 |  |
| 31 | infinity | 1.007 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 0 | -1.5086371E-04 | -4.3013186E-06 | 2.4186975E-07 | -1.0426824E-08 | 1.5727119E-10 |
| 22 | 0 | -2.3382801E-05 | 4.4151149E-06 | -9.8965393E-08 | 0 | 0 |
| 23 | 0 | 1.8416651E-04 | 5.5132901E-06 | -6.8891492E-08 | 4.5219416E-11 | 0 |
| 28 | 0 | 1.0093154E-03 | -3.555382E-05 | 1.2710906E-06 | -5.8154686E-08 | 0 |
| 29 | 0 | 1.4841642E-03 | -4.3512515E-05 | 1.103365E-06 | -5.5064467E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.01 | mm | 0.024 | printed | lens table of Table 7 in text.md |
| f_2 | focal length | position 2 | 25.11 | mm | 0.1 | printed | lens table of Table 7 in text.md |
| f_3 | focal length | position 3 | 104.91 | mm | 0.42 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: no angle or image height is printed.
- d6, d14, d23, d27: the table prints three values joined by "~", for the three positions.
