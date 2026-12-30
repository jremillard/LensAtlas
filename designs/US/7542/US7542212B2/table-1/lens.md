# Zoom lens, 11 elements, 1 to 23.451 mm, f/1.9 to 3.3

- lens: US7542212B2/table-1
- source: US7542212B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 23.451
- f_number: 1.9 to 3.3
- half_field_deg: 32.5 to 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capture apparatus". It has 11
elements and 4 aspheric surfaces. The focal length is 1 to 23.451 mm at f/1.9 to 3.3, with a half
field of 32.5 to 1.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.9 | 32.5 | 0.277 | 8.156 | 2.198 | 1.591 | 0.305218 |
| 2 | 4.842 | not given | not given | 5.32 | 3.113 | 0.981 | 2.809 | 0.31112 |
| 3 | 23.451 | 3.3 | 1.35 | 8.129 | 0.304 | 3.192 | 0.597 | 0.324792 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.175 | 0.38 | 1.84666 / 23.78 | element 1 |
| 2 | 8.787 | 1.292 | 1.6968 / 55.46 | element 2 |
| 3 | -75.913 | 0.057 | air |  |
| 4 | 8.376 | 0.759 | 1.8042 / 46.5 | element 3 |
| 5 | 24.664 | d5 | air |  |
| 6 | 24.664 | 0.163 | 1.83481 / 42.72 | element 4 |
| 7 | 2.562 | 0.821 | air |  |
| 8 | -3.146 | 0.171 | 1.7725 / 49.62 | element 5 |
| 9 | 4.377 | 0.451 | 1.94595 / 17.98 | element 6 |
| 10 | -324.133 | d10 | air |  |
| 11 | infinity | 0.418 | air | stop |
| 12 | 3.131 | 0.989 | 1.58313 / 59.46 | element 7, asphere |
| 13 | 6.769 | d13 | air | asphere |
| 14 | 5.035 | 0.532 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -7.676 | 0.171 | 1.92286 / 20.88 | element 9 |
| 16 | 19.501 | 0.533 | 1.48749 / 70.44 | element 10 |
| 17 | -3.378 | d17 | air |  |
| 18 | 13.528 | 0.38 | 1.5247 / 56.24 | element 11 |
| 19 | 28.217 | 1.139 | air | asphere |
| 20 | infinity | 0.535 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 5.8194E-04 | 8.6594E-04 | -5.5031E-05 | 1.1399E-04 |
| 13 | 0 | 5.6839E-03 | 2.9457E-03 | 4.7431E-04 | -6.1093E-05 |
| 14 | 0 | -8.3482E-03 | 2.0003E-03 | -7.4153E-04 | 6.3604E-05 |
| 19 | 0 | 9.5742E-03 | -2.8906E-02 | 6.084E-02 | -3.8259E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 4.842 | mm | 0.0194 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 23.451 | mm | 0.103 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
