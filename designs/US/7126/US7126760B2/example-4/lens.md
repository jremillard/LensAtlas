# Zoom lens, 15 elements, 4.629 to 33.312 mm, f/1.676 to 2.923

- lens: US7126760B2/example-4
- source: US7126760B2
- example: Example 4, table 10 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.629 to 33.312
- f_number: 1.676 to 2.923
- half_field_deg: 34.719 to 5.116
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Image stabilizing zoom
lens". It has 15 elements and 6 aspheric surfaces. The focal length is 4.629 to 33.312 mm at f/1.676
to 2.923, with a half field of 34.719 to 5.116 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 | d27 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.629 | 1.676 | 34.719 | 1 | 35 | 12.4 | 2 | 3.161178 |
| 2 | 27.81 | 2.538 | 6.119 | 28.37 | 7.63 | 8.411 | 5.989 | 3.160709 |
| 3 | 33.312 | 2.923 | 5.116 | 30 | 6 | 8.522 | 5.878 | 3.160766 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 350 | 2.5 | 1.84665 / 23.8 | element 1 |
| 2 | 49.119 | 7.75 | 1.49699 / 81.6 | element 2 |
| 3 | infinity | 0.2 | air |  |
| 4 | 70.535 | 4.9 | 1.806 / 40.7 | element 3 |
| 5 | 700 | 0.2 | air |  |
| 6 | 44.11 | 5.3 | 1.83499 / 42.7 | element 4 |
| 7 | 136.975 | d7 | air |  |
| 8 | 136.975 | 1 | 1.83499 / 42.7 | element 5 |
| 9 | 10.146 | 6 | air |  |
| 10 | -20.618 | 1.35 | 1.60602 / 57.4 | element 6, asphere |
| 11 | 20.618 | 1.35 | air | asphere |
| 12 | 26.469 | 3.6 | 1.84665 / 23.8 | element 7 |
| 13 | -26.469 | 1 | 1.83401 / 37.2 | element 8 |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 2.5 | air | stop |
| 16 | 22.941 | 3 | 1.5145 / 63.1 | element 9, asphere |
| 17 | -22.941 | 0.8 | air | asphere |
| 18 | infinity | 1.05 | 1.80518 / 25.4 | element 10 |
| 19 | 60 | 3.5 | air |  |
| 20 | -21.883 | 1 | 1.6968 / 55.6 | element 11 |
| 21 | 21.883 | 1.8 | 1.84665 / 23.8 | element 12 |
| 22 | infinity | d22 | air |  |
| 23 | 27.698 | 3 | 1.48749 / 70.4 | element 13 |
| 24 | -27.698 | 1 | 1.84665 / 23.8 | element 14 |
| 25 | 47.76 | 1 | air |  |
| 26 | 14.72 | 4.5 | 1.5145 / 63.1 | element 15, asphere |
| 27 | -14.72 | d27 | air | asphere |
| 28 | infinity | 20 | 1.58913 / 61.2 | plate |
| 29 | infinity | 3 | 1.51633 / 64.1 | plate |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0.222626 | 2.85535E-05 | 7.24352E-09 | -2.88411E-10 |
| 11 | 0.222626 | -2.85535E-05 | -7.24352E-09 | 2.88411E-10 |
| 16 | -0.240678 | -1.50534E-05 | -1.3633E-08 | 0 |
| 17 | -0.240678 | 1.50534E-05 | 1.3633E-08 | 0 |
| 26 | -1.40484 | -3.05492E-05 | 8.59011E-08 | 0 |
| 27 | -1.40484 | 3.05492E-05 | -8.59011E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.629 | mm | 0.0185 | printed | Example 4, table 10 in text.md |
| f_2 | focal length | position 2 | 27.81 | mm | 0.111 | printed | Example 4, table 10 in text.md |
| f_3 | focal length | position 3 | 33.312 | mm | 0.133 | printed | Example 4, table 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
