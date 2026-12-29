# Zoom lens, 9 elements, 2.973 to 8.568 mm, f/2.42 to 4.09

- lens: US6614599B1/example-7
- source: US6614599B1
- example: Example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.973 to 8.568
- f_number: 2.42 to 4.09
- half_field_deg: 37.9 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 9 elements and 2 aspheric surfaces. The focal length is 2.973 to 8.568 mm at
f/2.42 to 4.09, with a half field of 37.9 to 14.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d15 |
|---|---|---|---|---|---|
| 1 | 2.973 | 2.42 | 37.9 | 12.07 | 0.68 |
| 2 | 5.05 | 3.04 | 23.7 | 4.9 | 3.82 |
| 3 | 8.568 | 4.09 | 14.4 | 0.68 | 9.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.013 | 0.75 | 1.6968 / 55.53 | element 1 |
| 2 | 5.805 | 2.36 | air |  |
| 3 | 25.313 | 0.64 | 1.816 / 46.62 | element 2 |
| 4 | 6.158 | 0.07 | 1.52555 / 52.45 | element 3 |
| 5 | 4.813 | 2.1 | air | asphere |
| 6 | 10.175 | 1.49 | 1.80518 / 25.42 | element 4 |
| 7 | 52.93 | d7 | air |  |
| 8 | infinity | 0.65 | air | stop |
| 9 | 130.178 | 1 | 1.60311 / 60.64 | element 5, asphere |
| 10 | -8.73 | 0.34 | air |  |
| 11 | 4.132 | 3.55 | 1.61272 / 58.72 | element 6 |
| 12 | -6.617 | 0.34 | 1.74077 / 27.79 | element 7 |
| 13 | 3.048 | 1.46 | air |  |
| 14 | -39.71 | 0.99 | 1.60342 / 38.03 | element 8 |
| 15 | -7.754 | d15 | air |  |
| 16 | 9.702 | 1.86 | 1.56384 / 60.67 | element 9 |
| 17 | -12.781 | 2.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.6276E-03 | 1.46118E-09 | -2.79032E-06 | -7.03666E-09 |
| 9 | 0 | -3.86799E-04 | -2.9526E-05 | 7.94144E-06 | -5.69253E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.973 | mm | 0.0119 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 5.05 | mm | 0.0202 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 8.568 | mm | 0.0343 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
