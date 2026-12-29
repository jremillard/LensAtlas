# Zoom lens, 11 elements, 5.1 to 48.7 mm, f/2.9 to 4.1

- lens: US6101043A/example-11
- source: US6101043A
- example: Example 11, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.7
- f_number: 2.9 to 4.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 11 elements and 6
aspheric surfaces. The focal length is 5.1 to 48.7 mm at f/2.9 to 4.1. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 2.9 | not given | 0.5 | 12.284 | 5.529 | 1.832 | 2.512154 |
| 2 | 16 | 3.74 | not given | 12.971 | 4.883 | 1.347 | 6.013 | 2.515733 |
| 3 | 48.7 | 4.1 | not given | 23.475 | 0.5 | 0.2 | 7.161 | 2.533372 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.217 | 0.8 | 1.84666 / 23.82 | element 1 |
| 2 | 24.902 | 2.968 | 1.4931 / 83.58 | element 2 |
| 3 | -395.465 | 0.1 | air |  |
| 4 | 23.286 | 2.048 | 1.48749 / 70.44 | element 3 |
| 5 | 58.161 | d5 | air |  |
| 6 | 83.573 | 0.7 | 1.7725 / 49.77 | element 4, asphere |
| 7 | 9.371 | 3.909 | air | asphere |
| 8 | -7.275 | 0.6 | 1.7725 / 49.77 | element 5 |
| 9 | 9.509 | 0.165 | air |  |
| 10 | 10.889 | 1.166 | 1.84666 / 23.82 | element 6 |
| 11 | -29.625 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 5.757 | 1.862 | 1.59897 / 59.07 | element 7, asphere |
| 14 | 997.208 | 0.1 | air | asphere |
| 15 | 8.468 | 0.5 | 1.84666 / 23.82 | element 8 |
| 16 | 5.153 | d16 | air |  |
| 17 | 5.837 | 1.923 | 1.48749 / 70.44 | element 9 |
| 18 | 36.246 | 0.1 | air |  |
| 19 | 5.995 | 0.72 | 1.84778 / 27.58 | element 10 |
| 20 | 4.073 | 0.5 | air |  |
| 21 | 4.261 | 2.463 | 1.49926 / 62.44 | element 11, asphere |
| 22 | 6.138 | d22 | air | asphere |
| 23 | infinity | 3.4 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.1216E-04 | -3.2215E-06 | 9.0023E-08 | 0 |
| 7 | 0 | 2.7744E-04 | 2.4211E-06 | 1.6608E-07 | 0 |
| 13 | 0 | -6.6034E-04 | -2.1659E-05 | 5.3081E-07 | -1.8714E-07 |
| 14 | 0 | -2.9541E-04 | -5.9954E-06 | -1.2127E-06 | -7.7251E-08 |
| 21 | 0 | -3.2651E-04 | -2.2504E-05 | -2.0624E-06 | -4.4963E-07 |
| 22 | 0 | 1.8461E-03 | 5.5914E-05 | -1.3108E-05 | -8.95E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 48.7 | mm | 0.195 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
