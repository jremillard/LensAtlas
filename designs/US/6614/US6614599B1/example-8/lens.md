# Zoom lens, 8 elements, 3.293 to 9.524 mm, f/2.31 to 4

- lens: US6614599B1/example-8
- source: US6614599B1
- example: Example 8, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.293 to 9.524
- f_number: 2.31 to 4
- half_field_deg: 38 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 8 elements and 3 aspheric surfaces. The focal length is 3.293 to 9.524 mm at
f/2.31 to 4, with a half field of 38 to 15.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 |
|---|---|---|---|---|---|
| 1 | 3.293 | 2.31 | 38 | 12.14 | 0.75 |
| 2 | 5.609 | 2.93 | 23.8 | 4.96 | 4.32 |
| 3 | 9.524 | 4 | 15.6 | 0.75 | 10.31 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.12 | 0.83 | 1.6968 / 55.53 | element 1 |
| 2 | 10.332 | 3 | air | asphere |
| 3 | -965.135 | 0.72 | 1.816 / 46.62 | element 2 |
| 4 | 6.176 | 2.35 | air |  |
| 5 | 11.134 | 1.54 | 1.80518 / 25.42 | element 3 |
| 6 | 66.559 | d6 | air |  |
| 7 | infinity | 0.31 | air | stop |
| 8 | 17.836 | 1.25 | 1.60311 / 60.64 | element 4, asphere |
| 9 | -12.214 | 0.38 | air |  |
| 10 | 4.809 | 3.48 | 1.61272 / 58.72 | element 5 |
| 11 | -10.031 | 0.38 | 1.72825 / 28.46 | element 6 |
| 12 | 3.365 | 2.07 | air |  |
| 13 | 35.376 | 1.24 | 1.51633 / 64.14 | element 7 |
| 14 | -13.694 | d14 | air |  |
| 15 | 14.404 | 1.73 | 1.56384 / 60.67 | element 8, asphere |
| 16 | -11.239 | 3.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.28951E-04 | -1.40724E-06 | 9.12064E-13 | -1.28146E-10 |
| 8 | 0 | -2.35699E-04 | -4.89159E-06 | 1.5442E-06 | -1.27205E-07 |
| 15 | 0 | -9.39428E-04 | 5.60401E-05 | -4.51224E-06 | 1.2859E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.293 | mm | 0.0132 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 5.609 | mm | 0.0224 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 9.524 | mm | 0.0381 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
