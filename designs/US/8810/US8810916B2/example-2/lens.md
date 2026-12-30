# Zoom lens, 7 elements, 8.73 to 26.18 mm, f/2.71 to 4.6

- lens: US8810916B2/example-2
- source: US8810916B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.73 to 26.18
- f_number: 2.71 to 4.6
- half_field_deg: 35.94 to 11.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup apparatus". It has 7 elements and 6
aspheric surfaces. The focal length is 8.73 to 26.18 mm at f/2.71 to 4.6, with a half field of 35.94
to 11.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 8.73 | 2.71 | 35.935 | 17.22 | 5.67 | 2.03 |
| 2 | 15.12 | 3.4 | 19.28 | 6.52 | 12.75 | 1.69 |
| 3 | 26.18 | 4.6 | 11.155 | 0.42 | 24.6 | 0.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -15.222 | 0.84 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 15.602 | 1.6 | air | asphere |
| 3 | 57.141 | 2.14 | 1.92286 / 20.88 | element 2 |
| 4 | -38.844 | d4 | air |  |
| 5 | infinity | 0.42 | air | stop |
| 6 | 10.05 | 2.95 | 1.6779 / 55.34 | element 3, asphere |
| 7 | -21.329 | 0.14 | air | asphere |
| 8 | 14.187 | 2.95 | 1.62041 / 60.29 | element 4 |
| 9 | 55.76 | 1 | 1.80518 / 25.42 | element 5 |
| 10 | 5.928 | 5.48 | air |  |
| 11 | -152.754 | 2.95 | 1.58313 / 59.38 | element 6 |
| 12 | -14.16 | d12 | air | asphere |
| 13 | -20.078 | 1.58 | 1.58313 / 59.38 | element 7 |
| 14 | -9.331 | d14 | air | asphere |
| 15 | infinity | 1.12 | 1.51633 / 64.14 |  |
| 16 | infinity | 1.22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.41027E-05 | 3.65278E-06 | -3.59831E-08 | -5.33872E-10 |
| 2 | -1.09 | -1.42128E-04 | 3.91563E-06 | -4.13785E-09 | -5.33872E-10 |
| 6 | -0.977 | -4.13838E-05 | -7.7601E-06 | 4.17479E-07 | -1.40246E-08 |
| 7 | 0 | 1.17035E-04 | -9.7382E-06 | 4.5751E-07 | -1.48664E-08 |
| 12 | 0 | -1.23629E-04 | -1.32056E-06 | -2.93566E-08 | 0 |
| 14 | 0 | 7.24038E-04 | -2.94898E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.73 | mm | 0.0349 | printed | lens table of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 35.935 deg, position 1 | 5.4 | mm | 0.108 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 15.12 | mm | 0.0605 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 26.18 | mm | 0.105 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
