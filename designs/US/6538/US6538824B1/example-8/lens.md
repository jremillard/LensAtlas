# Zoom lens, 6 elements, 4.5005 to 12.89995 mm, f/2.5948 to 4.5341

- lens: US6538824B1/example-8
- source: US6538824B1
- example: Example 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5005 to 12.89995
- f_number: 2.5948 to 4.5341
- half_field_deg: 29.1 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Electronic image pickup equipment". It has
6 elements and 3 aspheric surfaces. The focal length is 4.5005 to 12.89995 mm at f/2.5948 to 4.5341,
with a half field of 29.1 to 11 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.5005 | 2.5948 | 29.1 | 12.53354 | 2.53628 | 1.50721 | 1.2092 |
| 2 | 8.68964 | 3.4651 | 16.1 | 3.58255 | 8.42336 | 2.01017 | 1.2092 |
| 3 | 12.89995 | 4.5341 | 11 | 1.5 | 16.33318 | 0.95839 | 1.2092 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.9239 | 0.5 | 1.6935 / 53.21 | element 1, asphere |
| 2 | 4.8243 | 3.5 | air |  |
| 3 | 6.2574 | 1.705 | 1.84666 / 23.78 | element 2 |
| 4 | 6.9719 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 4.4208 | 1.9988 | 1.8061 / 40.92 | element 3, asphere |
| 7 | 50 | 0.5 | 1.80518 / 25.42 | element 4 |
| 8 | 3.8298 | 0.5 | air |  |
| 9 | 10.5816 | 1.5384 | 1.6935 / 53.21 | element 5, asphere |
| 10 | -29.27 | d10 | air |  |
| 11 | 10.3884 | 2.4081 | 1.48749 / 70.23 | element 6 |
| 12 | -26.9384 | d12 | air |  |
| 13 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 14 | infinity | 1.5 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 3.3003E-04 | -8.0541E-07 | 1.0236E-07 |
| 6 | 0 | -3.2647E-04 | -2.0657E-05 | -1.2929E-06 |
| 9 | 0 | -4.601E-04 | -5.8571E-06 | 2.1198E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5005 | mm | 0.018 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 8.68964 | mm | 0.0348 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 12.89995 | mm | 0.0516 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
