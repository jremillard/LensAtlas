# Zoom lens, 15 elements, 18.04 to 84.96 mm, f/2.94 to 6

- lens: US10031323B2/example-4
- source: US10031323B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.04 to 84.96
- f_number: 2.94 to 6
- half_field_deg: 33.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 4 aspheric surfaces. The focal length is 18.04 to 84.96
mm at f/2.94 to 6, with a half field of 33.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 22 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d25 | d27 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.04 | 2.94 | 33.19 | 0.58 | 16.27 | 2.62 | 10.43 | 0.58 | 11.786292 |
| 2 | 41.76 | 5 | 16.595 | 10.81 | 6.29 | 8.56 | 4.39 | 0.69 | 22.729143 |
| 3 | 84.96 | 6 | 33.19 | 20.53 | 1.28 | 14.47 | 3.52 | 0.58 | 25.731998 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.112 | 2 | 1.94595 / 18 | element 1 |
| 2 | 63.888 | 6.06 | 1.6968 / 55.5 | element 2 |
| 3 | 1050.812 | 0.15 | air |  |
| 4 | 36.88 | 5.34 | 1.6968 / 55.5 | element 3 |
| 5 | 143.627 | d5 | air |  |
| 6 | 72.821 | 1.16 | 1.883 / 40.8 | element 4 |
| 7 | 12.77 | 5.7 | air |  |
| 8 | -28.799 | 1.16 | 1.883 / 40.8 | element 5, asphere |
| 9 | 63.191 | 0.13 | air |  |
| 10 | 29.919 | 3.12 | 1.94595 / 18 | element 6 |
| 11 | -54.899 | 2.75 | air |  |
| 12 | -20.92 | 0.93 | 1.854 / 40.4 | element 7, asphere |
| 13 | -90.252 | d13 | air |  |
| 14 | 21.679 | 3.74 | 1.6968 / 55.5 | element 8, asphere |
| 15 | 90.714 | 0.12 | air |  |
| 16 | 19.575 | 7.47 | 1.59282 / 68.6 | element 9 |
| 17 | -50.307 | 0.12 | air |  |
| 18 | 62.201 | 0.7 | 1.84666 / 23.8 | element 10 |
| 19 | 15.943 | 0.12 | air | asphere |
| 20 | 15.788 | 4.18 | 1.48749 / 70.2 | element 11 |
| 21 | -101.48 | 1.16 | air |  |
| 22 | infinity | d22 | air | stop |
| 23 | 272.154 | 0.7 | 1.6968 / 55.5 | element 12 |
| 24 | 17.4 | 2.09 | 1.84666 / 23.8 | element 13 |
| 25 | 21.457 | d25 | air |  |
| 26 | -22.11 | 0.75 | 1.58913 / 61.1 | element 14 |
| 27 | -30.237 | d27 | air |  |
| 28 | 21.727 | 4.89 | 1.48749 / 70.2 | element 15 |
| 29 | 2085.623 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -2.30829E-05 | 1.71728E-08 | 9.5318E-11 | -2.74176E-13 |
| 12 | 0.858338 | 5.57146E-06 | 6.59697E-08 | -9.18752E-10 | 8.56606E-12 |
| 14 | -0.176906 | -3.0372E-06 | -6.37897E-08 | -1.81295E-10 | 0 |
| 19 | 0.624337 | 4.57564E-05 | 2.09637E-07 | -1.19599E-09 | 1.23599E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.04 | mm | 0.0722 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.81 | mm | 0.0472 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 41.76 | mm | 0.167 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.76 | mm | 0.091 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 84.96 | mm | 0.34 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 25.78 | mm | 0.103 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
