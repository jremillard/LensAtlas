# Zoom lens, 12 elements, 14.55 to 140.01 mm, f/3.67 to 4.13

- lens: US6483648B1/example-11
- source: US6483648B1
- example: Example 11, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.55 to 140.01
- f_number: 3.67 to 4.13
- half_field_deg: 36.85 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 12 elements and 5
aspheric surfaces. The focal length is 14.55 to 140.01 mm at f/3.67 to 4.13, with a half field of
36.85 to 4.1 degrees. The table gives 3 positions.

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
| 1 | 14.55 | 3.672 | 36.85 | 0.778 | 28.15 | 7.647 | 8.506 | 27.003803 |
| 2 | 46.77 | 4.171 | 12.1 | 25.83 | 10.799 | 12.713 | 4.515 | 41.97059 |
| 3 | 140.01 | 4.133 | 4.1 | 41.824 | 0.1 | 20 | 1.068 | 52.136703 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 91.054 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 54.532 | 8.6 | 1.60311 / 60.64 | element 2 |
| 3 | -661.853 | 0.1 | air |  |
| 4 | 46.573 | 5 | 1.497 / 81.54 | element 3 |
| 5 | 142.871 | d5 | air |  |
| 6 | 95.771 | 0.85 | 1.801 / 34.97 | element 4, asphere |
| 7 | 15.11 | 6.363 | air |  |
| 8 | -35.351 | 0.85 | 1.744 / 44.78 | element 5, asphere |
| 9 | 18.436 | 0.1 | air |  |
| 10 | 18.41 | 4.7 | 1.84666 / 23.78 | element 6 |
| 11 | -41.901 | 1.51 | air |  |
| 12 | -19.59 | 0.75 | 1.741 / 52.64 | element 7 |
| 13 | -80.542 | d13 | air |  |
| 14 | infinity | 0.282 | air | stop |
| 15 | 24.082 | 3.75 | 1.48749 / 70.23 | element 8, asphere |
| 16 | -35.766 | d16 | air |  |
| 17 | -51.102 | 0.75 | 1.7725 / 49.6 | element 9 |
| 18 | 81.248 | d18 | air |  |
| 19 | 68.833 | 4.215 | 1.497 / 81.54 | element 10 |
| 20 | -14.308 | 0.6 | 1.80518 / 25.42 | element 11 |
| 21 | -20.792 | 14.798 | air |  |
| 22 | 19.914 | 1.972 | 1.60311 / 60.64 | element 12, asphere |
| 23 | 30.732 | d23 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 3.86E-06 | 1.8443E-08 | 3.8163E-11 | 0 |
| 8 | 0 | 4.7757E-06 | -4.2943E-08 | -9.0332E-10 | 5.7484E-12 |
| 15 | 0 | -2.4127E-05 | -5.6179E-08 | 1.9592E-09 | -1.7954E-11 |
| 22 | 0 | -4.2522E-07 | -7.5812E-09 | 4.7213E-11 | 1.3999E-13 |
| 23 | 0 | 1.2987E-05 | -5.1984E-10 | 1.2972E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.55 | mm | 0.0582 | printed | lens table of Example 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 27.005 | mm | 0.108 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 46.77 | mm | 0.187 | printed | lens table of Example 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.973 | mm | 0.168 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 140.01 | mm | 0.56 | printed | lens table of Example 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 52.142 | mm | 0.209 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
