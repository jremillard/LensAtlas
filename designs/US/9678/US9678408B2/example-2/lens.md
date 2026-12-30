# Zoom lens, 12 elements, 9.04 to 42.68 mm, f/2.06 to 4.12

- lens: US9678408B2/example-2
- source: US9678408B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.04 to 42.68
- f_number: 2.06 to 4.12
- half_field_deg: 35.59 to 10.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 9.04 to 42.68
mm at f/2.06 to 4.12, with a half field of 35.59 to 10.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d18 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.04 | 2.06 | 35.59 | 0.31 | 13.19 | 5.94 | 0.79 | 2.15 | 7.392295 |
| 2 | 18.02 | 3.09 | 23.02 | 5.84 | 5.06 | 3.4 | 1.21 | 1.46 | 14.195152 |
| 3 | 42.68 | 4.12 | 10.47 | 19.8 | 0.7 | 0.86 | 2.36 | 0.8 | 20.219895 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.296 | 0.85 | 1.94595 / 18 | element 1 |
| 2 | 23.955 | 3.11 | 1.8042 / 46.5 | element 2 |
| 3 | 106.557 | d3 | air |  |
| 4 | 57.646 | 0.67 | 1.7725 / 49.6 | element 3 |
| 5 | 9.143 | 5.81 | air |  |
| 6 | -17.113 | 0.4 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 2352.44 | 0.1 | air |  |
| 8 | 45.462 | 1.14 | 1.95906 / 17.5 | element 5 |
| 9 | -128.137 | d9 | air |  |
| 10 | infinity | d10 | air |  |
| 11 | 14.583 | 2.86 | 1.76802 / 49.2 | element 6, asphere |
| 12 | -47.081 | 1.06 | air | asphere |
| 13 | 14.632 | 1.59 | 1.83481 / 42.7 | element 7 |
| 14 | 65.33 | 0.45 | 1.85478 / 24.8 | element 8 |
| 15 | 8.902 | 3.16 | air |  |
| 16 | infinity | 1.17 | air |  |
| 17 | 25.593 | 4 | 1.497 / 81.5 | element 9 |
| 18 | -10.938 | d18 | air |  |
| 19 | -25.901 | 0.4 | 1.83621 / 42.8 | element 10 |
| 20 | 43.886 | 2.32 | air | asphere |
| 21 | 17.379 | 2.49 | 1.60656 / 43 | element 11 |
| 22 | -65.776 | d22 | air |  |
| 23 | -121.548 | 0.65 | 1.60935 / 62.2 | element 12 |
| 24 | 24.758 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.28641E-06 | 1.21491E-07 | -1.31342E-08 | 1.25681E-10 |
| 11 | 0 | -1.07907E-04 | 1.16792E-06 | 0 | 0 |
| 12 | 0 | -1.76924E-05 | 1.6499E-06 | -8.50384E-10 | -1.53185E-11 |
| 20 | 0 | 9.64784E-05 | 3.89331E-07 | 1.27553E-09 | -2.48616E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.04 | mm | 0.0362 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.42 | mm | 0.0297 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 18.02 | mm | 0.0721 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.23 | mm | 0.0569 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 42.68 | mm | 0.171 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 20.28 | mm | 0.0811 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
