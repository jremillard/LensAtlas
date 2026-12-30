# Zoom lens, 5 elements, 5.96 to 16.64 mm, f/3.13 to 5.24

- lens: US7405889B2/example-15
- source: US7405889B2
- example: Example 15, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.96 to 16.64
- f_number: 3.13 to 5.24
- half_field_deg: 32.405 to 12.24
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. and Olympus Corporation from the patent "Optical system and
imaging system incorporating it". It has 5 elements and 3 aspheric surfaces. The focal length is
5.96 to 16.64 mm at f/3.13 to 5.24, with a half field of 32.41 to 12.24 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 5.96 | 3.13 | 32.405 | 12.66 | 9.5 |
| 2 | 10 | 3.92 | 20.035 | 5.55 | 13.08 |
| 3 | 16.64 | 5.24 | 12.24 | 1.37 | 18.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.691 | 1.2 | 1.804 / 46.57 | element 1 |
| 2 | 4.393 | 2.33 | air | asphere |
| 3 | 8.294 | 1.62 | 1.84666 / 23.78 | element 2 |
| 4 | 16.326 | d4 | air |  |
| 5 | infinity | -0.26 | air | stop |
| 6 | 4.567 | 3.01 | 1.497 / 81.54 | element 3, asphere |
| 7 | 66.799 | 1.67 | 1.92286 / 18.9 | element 4 |
| 8 | 13.949 | 1.11 | 1.51603 / 64.02 | element 5 |
| 9 | -32.135 | d9 | air | asphere |
| 10 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.704 | 2.10637E-04 | 1.07255E-06 | -3.7175E-08 | 5.72629E-09 |
| 6 | -3.13 | 4.08852E-03 | -1.44925E-04 | 1.73649E-06 | 7.90457E-07 |
| 9 | -10.672 | 3.03679E-03 | 1.53844E-04 | -7.79567E-05 | 1.49615E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.96 | mm | 0.0238 | printed | lens table of Example 15 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Example 15 in text.md |
| f_3 | focal length | position 3 | 16.64 | mm | 0.0666 | printed | lens table of Example 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
