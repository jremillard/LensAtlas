# Zoom lens, 9 elements, 6.62 to 31.73 mm, f/3.41 to 5.02

- lens: US7450314B2/example-2
- source: US7450314B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 31.73
- f_number: 3.41 to 5.02
- half_field_deg: 33.78 to 6.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.62 to 31.73 mm at
f/3.41 to 5.02, with a half field of 33.78 to 6.92 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.41 | 33.785 | 0.57 | 11.02 | 0.4 | 3.33 | 4.05 |
| 2 | 14.22 | 4.35 | 15.19 | 5.04 | 6 | 2.6 | 6.79 | 3.45 |
| 3 | 31.73 | 5.02 | 6.92 | 9.51 | 0.43 | 0.22 | 11.99 | 2.87 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.726 | 3.17 | 1.497 / 81.54 | element 1, asphere |
| 2 | -85.837 | d2 | air | asphere |
| 3 | -38.043 | 0.8 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 9.226 | 2.19 | air | asphere |
| 5 | -9.23 | 0.7 | 1.58913 / 61.14 | element 3 |
| 6 | 25.936 | 1.48 | 1.92286 / 18.9 | element 4 |
| 7 | -36.175 | d7 | air |  |
| 8 | infinity | 0.37 | air | stop |
| 9 | 7.8 | 2.22 | 1.77377 / 47.17 | element 5, asphere |
| 10 | -6.8 | 0.61 | 1.68893 / 31.16 | element 6 |
| 11 | 20.47 | d11 | air | asphere |
| 12 | 5.311 | 2.07 | 1.883 / 40.76 | element 7 |
| 13 | -1158.189 | 0.51 | 2.00069 / 25.46 | element 8 |
| 14 | 4.141 | d14 | air |  |
| 15 | 30.007 | 2.35 | 1.80518 / 25.42 | element 9 |
| 16 | -14.743 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.82405E-05 | -2.53266E-07 | 0 | 0 |
| 2 | 0 | 6.18637E-06 | -6.21578E-08 | 0 | 0 |
| 3 | 0 | 3.72444E-04 | -4.17444E-06 | 8.99176E-08 | -1.56083E-09 |
| 4 | -1.57 | 5.05344E-04 | 1.07045E-05 | 8.83402E-09 | 8.19063E-09 |
| 9 | -0.939 | 7.47118E-04 | 1.87059E-05 | -5.14211E-07 | -8.51175E-08 |
| 11 | 0 | 1.47264E-03 | 4.2895E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.22 | mm | 0.0569 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 31.73 | mm | 0.127 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
