# Zoom lens, 10 elements, 4.8 to 33.593 mm, f/3.17 to 5.98

- lens: US8472124B2/example-3
- source: US8472124B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 33.593
- f_number: 3.17 to 5.98
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 10 elements and 9 aspheric surfaces. The focal length
is 4.8 to 33.593 mm at f/3.17 to 5.98. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.79957 | 3.1675 | not given | 0.4 | 8.222 | 2.60114 | 3.27546 |
| 2 | 12.5602 | 4.5878 | not given | 5.7502 | 3.56049 | 7.58304 | 3.28529 |
| 3 | 33.5925 | 5.98 | not given | 12.0671 | 0.7 | 13.5331 | 1.49568 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.6138 | 0.1 | 1.63387 / 23.38 | element 1, asphere |
| 2 | 8.3766 | 3.2865 | 1.53071 / 55.69 | element 2, asphere |
| 3 | 84.2186 | d3 | air | asphere |
| 4 | 84.174 | 0.7 | 1.883 / 40.76 | element 3 |
| 5 | 4.1516 | 1.9 | air |  |
| 6 | -38.7681 | 1 | 1.63387 / 23.38 | element 4, asphere |
| 7 | -4.9893 | 0.8 | 1.53071 / 55.69 | element 5, asphere |
| 8 | 221.7501 | d8 | air | asphere |
| 9 | infinity | -0.3 | air | stop |
| 10 | 5.6005 | 1.8029 | 1.58313 / 59.38 | element 6, asphere |
| 11 | -6.6846 | 0.1 | air | asphere |
| 12 | 7.5088 | 1.5987 | 1.6968 / 55.53 | element 7 |
| 13 | -10.4416 | 0.3 | 1.69895 / 30.13 | element 8 |
| 14 | 3.3324 | d14 | air |  |
| 15 | -13.4131 | 1.5 | 1.53071 / 55.69 | element 9 |
| 16 | -7.8791 | d16 | air |  |
| 17 | 17.893 | 1.2 | 1.53071 / 55.69 | element 10, asphere |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5524 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.2038E-05 | 9.2429E-07 | -6.6982E-10 | 0 |
| 2 | 0 | -1.4453E-04 | 3.0174E-06 | -4.5448E-08 | 0 |
| 3 | 0 | -4.0937E-05 | 2.1932E-06 | -1.4276E-08 | 8.5105E-12 |
| 6 | 33.6212 | -1.4314E-03 | -2.2132E-06 | -9.1737E-06 | 3.8832E-07 |
| 7 | 0 | 3.6629E-04 | -1.3701E-04 | 0 | 0 |
| 8 | 0 | -2.4362E-03 | 1.4641E-05 | -2.5838E-06 | 0 |
| 10 | 0.0262 | -3.1344E-03 | -4.2912E-05 | -3.7353E-05 | -3.0172E-06 |
| 11 | -6.1008 | -3.1838E-03 | 7.6146E-05 | -5.0105E-05 | 0 |
| 17 | 0 | -1.335E-03 | 3.3013E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.79957 | mm | 0.0192 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 12.5602 | mm | 0.0502 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 33.5925 | mm | 0.134 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
