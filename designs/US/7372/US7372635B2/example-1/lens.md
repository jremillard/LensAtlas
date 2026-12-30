# Zoom lens, 10 elements, 6.898 to 19.67 mm, f/3.57 to 5.1

- lens: US7372635B2/example-1
- source: US7372635B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.898 to 19.67
- f_number: 3.57 to 5.1
- half_field_deg: 30.3 to 10.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Optical path bending type zoom lens system and
image taking apparatus including the same". It has 10 elements and 6 aspheric surfaces. The focal
length is 6.898 to 19.67 mm at f/3.57 to 5.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.898 | 3.57 | 30.3 | 0.5 | 6.24 | 7.21 | 2.61 | 3.12 |
| 2 | 11.557 | 4.27 | 17.8 | 3.71 | 2.99 | 5.05 | 5.29 | 2.66 |
| 3 | 19.67 | 5.1 | 10.7 | 5.73 | 1 | 1.2 | 9.07 | 2.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 295.026 | 0.8 | 1.92286 / 20.88 | element 1 |
| 2 | 11.061 | 1.4 | air |  |
| 3 | infinity | 7.4 | 1.834 / 37.16 |  |
| 4 | infinity | 0.15 | air |  |
| 5 | 16.187 | 2.4 | 1.77377 / 47.17 | element 2, asphere |
| 6 | -15.754 | d6 | air | asphere |
| 7 | 144.141 | 0.7 | 1.883 / 40.76 | element 3 |
| 8 | 14.573 | 1.15 | air |  |
| 9 | -10.681 | 0.7 | 1.883 / 40.76 | element 4 |
| 10 | 15.091 | 1.9 | 1.92286 / 20.88 | element 5 |
| 11 | -29.145 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 8.042 | 4.01 | 1.58313 / 59.46 | element 6, asphere |
| 14 | -22.78 | 0.2 | air | asphere |
| 15 | 6.659 | 3.68 | 1.497 / 81.54 | element 7 |
| 16 | 74.227 | 0.8 | 1.84666 / 23.78 | element 8 |
| 17 | 4.449 | d17 | air |  |
| 18 | 27.385 | 0.8 | 1.84666 / 23.78 | element 9 |
| 19 | 12.421 | 0.2 | air |  |
| 20 | 10.83 | 2.5 | 1.48749 / 70.23 | element 10, asphere |
| 21 | -12.101 | d21 | air | asphere |
| 22 | infinity | 0.88 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.89 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -8.31125E-05 | -1.49859E-07 | 1.31609E-07 | -6.1043E-09 |
| 6 | 0 | -1.07939E-05 | 2.74948E-06 | -1.35732E-08 | -3.44642E-09 |
| 13 | 0 | 7.10303E-06 | 5.21257E-06 | 8.01135E-07 | -4.0737E-08 |
| 14 | 0 | 4.85355E-04 | 1.71401E-05 | 2.3766E-08 | 0 |
| 20 | 0 | -3.10795E-04 | 2.67988E-05 | 2.65967E-08 | -1.19394E-07 |
| 21 | 0 | -4.20742E-04 | 3.97404E-05 | 1.06118E-09 | -1.23676E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.898 | mm | 0.0276 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 11.557 | mm | 0.0462 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 19.67 | mm | 0.0787 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
