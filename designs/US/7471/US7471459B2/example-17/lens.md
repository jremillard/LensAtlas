# Zoom lens, 6 elements, 6.621 to 19.118 mm, f/3.44 to 5.76

- lens: US7471459B2/example-17
- source: US7471459B2
- example: Example 17, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.621 to 19.118
- f_number: 3.44 to 5.76
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 4 aspheric surfaces. The focal length is 6.621 to 19.118 mm
at f/3.44 to 5.76. The table gives 3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.621 | 3.44 | not given | 12.85 | 3.39 | 5.08 |
| 2 | 12.744 | 4.57 | not given | 4.04 | 3.5 | 9.49 |
| 3 | 19.118 | 5.76 | not given | 0.9 | 4.15 | 13.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.249 | 1 | 1.8061 / 40.92 | element 1 |
| 2 | 4.545 | 1.68 | air | asphere |
| 3 | 6.745 | 1.62 | 2.00069 / 25.46 | element 2 |
| 4 | 10 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.591 | 1.98 | 1.8061 / 40.92 | element 3, asphere |
| 7 | 50 | 0.55 | 1.74 / 28.3 | element 4 |
| 8 | 3.147 | 1.75 | 1.58313 / 59.38 | element 5 |
| 9 | 8.3 | d9 | air | asphere |
| 10 | 11.436 | 1.2 | 1.52511 / 56.22 | element 6, asphere |
| 11 | 85.514 | d11 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.069 | 9.82367E-04 | 6.13229E-06 | 4.16082E-07 | -1.47859E-09 |
| 6 | -1.111 | 1.36092E-03 | 2.4684E-05 | 1.69262E-06 | -1.1642E-07 |
| 9 | 0 | 3.5331E-03 | 2.64589E-04 | 2.99098E-05 | 2.87001E-06 |
| 10 | 0 | -2.73474E-04 | 2.44609E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.621 | mm | 0.0265 | printed | lens table of Example 17 in text.md |
| f_2 | focal length | position 2 | 12.744 | mm | 0.051 | printed | lens table of Example 17 in text.md |
| f_3 | focal length | position 3 | 19.118 | mm | 0.0765 | printed | lens table of Example 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
