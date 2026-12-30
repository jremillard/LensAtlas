# Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.09 to 4.91

- lens: US7477457B2/example-11
- source: US7477457B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 24.29
- f_number: 3.09 to 4.91
- half_field_deg: 40.075 to 8.825
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and electronic image pickup
apparatus using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 5.06 to
24.29 mm at f/3.09 to 4.91, with a half field of 40.075 to 8.825 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.09 | 40.075 | 0.73 | 10.76 | 2.74 | 2.81 |
| 2 | 12.01 | 4.69 | 17.84 | 3.65 | 3.56 | 9.08 | 3.04 |
| 3 | 24.29 | 4.91 | 8.825 | 13.26 | 0.77 | 10.01 | 2.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.964 | 0.8 | 1.92286 / 18.9 | element 1 |
| 2 | 15.354 | 0.22 | air |  |
| 3 | 16.981 | 3.1 | 1.76802 / 49.24 | element 2 |
| 4 | 321.532 | d4 | air |  |
| 5 | -79.4 | 0.82 | 1.883 / 40.76 | element 3, asphere |
| 6 | 6.026 | 2.65 | air | asphere |
| 7 | -512.296 | 2 | 2.0017 / 20.64 | element 4 |
| 8 | -14.19 | 0.13 | air |  |
| 9 | -10.837 | 0.67 | 1.816 / 46.62 | element 5, asphere |
| 10 | -38.82 | d10 | air |  |
| 11 | infinity | 0.1 | air | stop |
| 12 | 5.567 | 2.7 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -10.835 | 0.1 | air | asphere |
| 14 | 5.426 | 1.39 | 1.59201 / 67.02 | element 7 |
| 15 | 13.374 | 0.8 | 2.00069 / 25.46 | element 8 |
| 16 | 3.434 | d16 | air |  |
| 17 | 21.181 | 2.07 | 1.7433 / 49.33 | element 9, asphere |
| 18 | -23.592 | d18 | air |  |
| 19 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 20 | infinity | 0.5 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.81913E-04 | -7.45514E-06 | 1.16696E-07 | -6.24258E-10 |
| 6 | 0 | 3.02384E-05 | 2.1107E-05 | -1.27196E-06 | 4.98377E-09 |
| 9 | -0.063 | 2.66985E-04 | 5.08873E-06 | -1.46937E-07 | 0 |
| 12 | 0 | -9.20807E-04 | -4.91248E-06 | -3.02284E-06 | 3.84485E-07 |
| 13 | 0 | 5.02906E-04 | 7.33058E-06 | -5.38763E-06 | 6.41876E-07 |
| 17 | 0 | 2.80646E-06 | 1.03678E-05 | -3.21345E-07 | 4.86255E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 12.01 | mm | 0.048 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 24.29 | mm | 0.0972 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
