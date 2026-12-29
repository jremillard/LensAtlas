# Zoom lens, 8 elements, 4.374 to 12.648 mm, f/2.31 to 4

- lens: US6614599B1/example-4
- source: US6614599B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.374 to 12.648
- f_number: 2.31 to 4
- half_field_deg: 38 to 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 8 elements and 3 aspheric surfaces. The focal length is 4.374 to 12.648 mm
at f/2.31 to 4, with a half field of 38 to 15.6 degrees. The table gives 3 positions.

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
| 1 | 4.374 | 2.31 | 38 | 16.12 | 1 |
| 2 | 7.448 | 2.93 | 23.8 | 6.58 | 5.73 |
| 3 | 12.648 | 4 | 15.6 | 1 | 13.69 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.199 | 1.1 | 1.6968 / 55.53 | element 1 |
| 2 | 13.721 | 3.98 | air | asphere |
| 3 | -1281.699 | 0.95 | 1.816 / 46.62 | element 2 |
| 4 | 8.202 | 3.12 | air |  |
| 5 | 14.786 | 2.05 | 1.80518 / 25.42 | element 3 |
| 6 | 88.39 | d6 | air |  |
| 7 | infinity | 0.42 | air | stop |
| 8 | 23.686 | 1.66 | 1.60311 / 60.64 | element 4, asphere |
| 9 | -16.22 | 0.5 | air |  |
| 10 | 6.386 | 4.62 | 1.61272 / 58.72 | element 5 |
| 11 | -13.321 | 0.5 | 1.72825 / 28.46 | element 6 |
| 12 | 4.469 | 2.75 | air |  |
| 13 | 46.98 | 1.64 | 1.51633 / 64.14 | element 7 |
| 14 | -18.186 | d14 | air |  |
| 15 | 19.128 | 2.3 | 1.56384 / 60.67 | element 8, asphere |
| 16 | -14.925 | 4.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.83153E-04 | -3.40705E-07 | 1.2521E-13 | -9.97522E-12 |
| 8 | 0 | -1.00639E-04 | -1.1843E-06 | 2.11991E-07 | -9.90194E-09 |
| 15 | 0 | -4.01115E-04 | 1.35678E-05 | -6.19449E-07 | 1.00098E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.374 | mm | 0.0175 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 7.448 | mm | 0.0298 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 12.648 | mm | 0.0506 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
