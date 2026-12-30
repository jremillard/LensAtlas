# Zoom lens, 9 elements, 6.62 to 31.74 mm, f/3.41 to 4.88

- lens: US7450314B2/example-13
- source: US7450314B2
- example: Example 13, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 31.74
- f_number: 3.41 to 4.88
- half_field_deg: 33.99 to 6.885
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.62 to 31.74 mm at
f/3.41 to 4.88. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.41 | 33.99 | 0.57 | 10.77 | 0.47 | 3.35 | 4.04 |
| 2 | 14.42 | 4.35 | 15.005 | 5.41 | 5.89 | 2.62 | 6.91 | 3.32 |
| 3 | 31.74 | 4.88 | 6.885 | 10.11 | 0.43 | 0.25 | 11.39 | 2.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.998 | 3.45 | 1.43875 / 94.93 | element 1, asphere |
| 2 | -56.964 | d2 | air | asphere |
| 3 | -29.93 | 0.8 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 9.186 | 2.19 | air | asphere |
| 5 | -9.158 | 0.7 | 1.58913 / 61.14 | element 3 |
| 6 | 27.313 | 1.48 | 1.92286 / 18.9 | element 4 |
| 7 | -29.143 | d7 | air |  |
| 8 | infinity | 0.37 | air | stop |
| 9 | 7.8 | 2.2 | 1.77377 / 47.17 | element 5, asphere |
| 10 | -6.8 | 0.61 | 1.68893 / 31.16 | element 6 |
| 11 | 20.54 | d11 | air | asphere |
| 12 | 5.367 | 2.08 | 1.883 / 40.76 | element 7 |
| 13 | -114.106 | 0.51 | 2.00069 / 25.46 | element 8 |
| 14 | 4.18 | d14 | air |  |
| 15 | 28.481 | 2.35 | 1.80518 / 25.42 | element 9 |
| 16 | -14.752 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.62 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.35458E-05 | -2.41873E-07 | 0 | 0 |
| 2 | 0 | 1.27194E-05 | -1.28219E-08 | 0 | 0 |
| 3 | 0 | 3.93377E-04 | -4.71194E-06 | 7.44028E-08 | -1.26789E-09 |
| 4 | -0.854 | 3.85073E-04 | 1.09184E-05 | -6.06903E-09 | 3.00577E-09 |
| 9 | -0.89 | 7.37916E-04 | 1.63555E-05 | -1.04707E-07 | -1.09038E-07 |
| 11 | 0 | 1.45721E-03 | 4.23048E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 14.42 | mm | 0.0577 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 31.74 | mm | 0.127 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
