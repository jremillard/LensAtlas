# Zoom lens, 9 elements, 4.387 to 12.643 mm, f/2.42 to 4.09

- lens: US6614599B1/example-5
- source: US6614599B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.387 to 12.643
- f_number: 2.42 to 4.09
- half_field_deg: 37.9 to 14.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 9 elements and 2 aspheric surfaces. The focal length is 4.387 to 12.643 mm
at f/2.42 to 4.09, with a half field of 37.9 to 14.9 degrees. The table gives 3 positions.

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
| 1 | 4.387 | 2.42 | 37.9 | 17.82 | 1 |
| 2 | 7.451 | 3.04 | 24.2 | 7.23 | 5.63 |
| 3 | 12.643 | 4.09 | 14.9 | 1 | 13.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.677 | 1.1 | 1.6968 / 55.53 | element 1 |
| 2 | 8.565 | 3.49 | air |  |
| 3 | 37.351 | 0.95 | 1.816 / 46.62 | element 2 |
| 4 | 9.087 | 0.1 | 1.52555 / 52.45 | element 3 |
| 5 | 7.102 | 3.09 | air | asphere |
| 6 | 15.013 | 2.2 | 1.80518 / 25.42 | element 4 |
| 7 | 78.101 | d7 | air |  |
| 8 | infinity | 0.96 | air | stop |
| 9 | 192.084 | 1.47 | 1.60311 / 60.64 | element 5, asphere |
| 10 | -12.882 | 0.5 | air |  |
| 11 | 6.097 | 5.24 | 1.61272 / 58.72 | element 6 |
| 12 | -9.764 | 0.5 | 1.74077 / 27.79 | element 7 |
| 13 | 4.498 | 2.15 | air |  |
| 14 | -58.594 | 1.47 | 1.60342 / 38.03 | element 8 |
| 15 | -11.441 | d15 | air |  |
| 16 | 14.316 | 2.75 | 1.56384 / 60.67 | element 9 |
| 17 | -18.86 | 4.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.06617E-04 | 2.08894E-10 | -1.83217E-07 | -2.1221E-10 |
| 9 | 0 | -1.20398E-04 | -4.22111E-06 | 5.21447E-07 | -1.71674E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.387 | mm | 0.0175 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 7.451 | mm | 0.0298 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 12.643 | mm | 0.0506 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
