# Zoom lens, 9 elements, 4.386 to 12.642 mm, f/2.36 to 3.99

- lens: US6614599B1/example-1
- source: US6614599B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.386 to 12.642
- f_number: 2.36 to 3.99
- half_field_deg: 37.9 to 14.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 9 elements and 3 aspheric surfaces. The focal length is 4.386 to 12.642 mm
at f/2.36 to 3.99, with a half field of 37.9 to 14.4 degrees. The table gives 3 positions.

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
| 1 | 4.386 | 2.36 | 37.9 | 17.15 | 1 |
| 2 | 7.451 | 2.96 | 23.7 | 6.98 | 5.01 |
| 3 | 12.642 | 3.99 | 14.4 | 1 | 11.77 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.608 | 1.1 | 1.6968 / 55.53 | element 1 |
| 2 | 9.922 | 2.42 | air |  |
| 3 | 27.009 | 0.95 | 1.7859 / 44.2 | element 2 |
| 4 | 8.504 | 0.1 | 1.52555 / 52.45 | element 3 |
| 5 | 6.982 | 2.73 | air | asphere |
| 6 | 12.311 | 2.23 | 1.80518 / 25.42 | element 4 |
| 7 | 32.087 | d7 | air |  |
| 8 | infinity | 0.94 | air | stop |
| 9 | 30.723 | 1.6 | 1.60311 / 60.64 | element 5, asphere |
| 10 | -12.949 | 0.5 | air |  |
| 11 | 5.242 | 3.55 | 1.61272 / 58.72 | element 6 |
| 12 | -89.064 | 0.5 | 1.74077 / 27.79 | element 7 |
| 13 | 3.847 | 2.19 | air |  |
| 14 | -20.881 | 1.37 | 1.51633 / 64.14 | element 8 |
| 15 | -9.365 | d15 | air |  |
| 16 | 39.137 | 2.46 | 1.56384 / 60.67 | element 9, asphere |
| 17 | -9.532 | 4.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.37407E-04 | 2.95376E-10 | -1.05245E-07 | -2.15246E-09 |
| 9 | 0 | -2.05174E-04 | -6.60605E-06 | 8.45958E-07 | -3.81345E-08 |
| 16 | 0 | -5.57767E-04 | 1.64691E-05 | -8.27513E-07 | 1.69001E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.386 | mm | 0.0175 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 7.451 | mm | 0.0298 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 12.642 | mm | 0.0506 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
