# Zoom lens, 8 elements, 2.635 to 7.62 mm, f/2.31 to 4

- lens: US6614599B1/example-11
- source: US6614599B1
- example: Example 11, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.635 to 7.62
- f_number: 2.31 to 4
- half_field_deg: 37.9 to 15.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system, and image pickup system
using the same". It has 8 elements and 3 aspheric surfaces. The focal length is 2.635 to 7.62 mm at
f/2.31 to 4, with a half field of 37.9 to 15.8 degrees. The table gives 3 positions.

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
| 1 | 2.635 | 2.31 | 37.9 | 9.05 | 0.6 |
| 2 | 4.487 | 2.93 | 24 | 3.73 | 3.5 |
| 3 | 7.62 | 4 | 15.8 | 0.6 | 8.36 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.619 | 0.57 | 1.6968 / 55.53 | element 1 |
| 2 | 4.093 | 2.07 | air |  |
| 3 | 15.51 | 0.42 | 1.7859 / 44.2 | element 2 |
| 4 | 4.063 | 1.5 | air | asphere |
| 5 | 8.342 | 1.27 | 1.80518 / 25.42 | element 3 |
| 6 | 61.897 | d6 | air |  |
| 7 | infinity | 0.42 | air | stop |
| 8 | 5.236 | 2.36 | 1.60311 / 60.64 | element 4, asphere |
| 9 | -11.121 | 0.3 | air |  |
| 10 | 5.726 | 2.08 | 1.61272 / 58.72 | element 5 |
| 11 | -6.055 | 0.3 | 1.74077 / 27.79 | element 6 |
| 12 | 2.955 | 2.06 | air |  |
| 13 | 9.461 | 0.61 | 1.60342 / 38.03 | element 7 |
| 14 | 10391.82 | d14 | air |  |
| 15 | 6.809 | 1.07 | 1.56384 / 60.67 | element 8, asphere |
| 16 | -29.066 | 2.38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.63379E-03 | -2.53552E-05 | -9.03111E-06 | -3.56959E-08 |
| 8 | 0 | -1.2832E-03 | -2.03529E-05 | -6.7696E-07 | -1.22132E-08 |
| 15 | 0 | -1.23704E-03 | 1.72577E-04 | -2.38467E-05 | 1.22142E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.635 | mm | 0.0105 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 4.487 | mm | 0.0179 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 7.62 | mm | 0.0305 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
