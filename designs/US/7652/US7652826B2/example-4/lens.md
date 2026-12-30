# Zoom lens, 5 elements, 5.8 to 22.2 mm, f/2.95 to 6

- lens: US7652826B2/example-4
- source: US7652826B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.8 to 22.2
- f_number: 2.95 to 6
- half_field_deg: 38.275 to 9.815
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Three-unit zoom lens system and image pickup
apparatus using the same". It has 5 elements and 4 aspheric surfaces. The focal length is 5.8 to
22.2 mm at f/2.95 to 6, with a half field of 38.275 to 9.815 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 5.8 | 2.95 | 38.275 | 17.07 | 1.56 | 6.64 |
| 2 | 11.5 | 4.01 | 18.77 | 5.95 | 1.56 | 11.02 |
| 3 | 22.2 | 6 | 9.815 | 0.49 | 1.57 | 19.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -44.119 | 0.7 | 1.883 / 40.76 | element 1 |
| 2 | 6.743 | 2.11 | air | asphere |
| 3 | 13.925 | 1.48 | 2.00069 / 25.46 | element 2 |
| 4 | 67.476 | d4 | air |  |
| 5 | infinity | 0 | air |  |
| 6 | 3.809 | 3.42 | 1.497 / 81.54 | element 3, asphere |
| 7 | -13.13 | 1.14 | 2.00069 / 25.46 | element 4 |
| 8 | -19.141 | 0.1 | air | asphere |
| 9 | infinity | d9 | air |  |
| 10 | -4.878 | 0.7 | 1.90366 / 31.32 | element 5, asphere |
| 11 | -8.942 | d11 | air |  |
| 12 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.49 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -3.98131E-04 | 5.35977E-06 | -5.75098E-07 | 6.89098E-09 |
| 6 | -0.272 | -5.88555E-07 | 5.16624E-06 | 6.09708E-07 | 0 |
| 8 | 0 | 4.38763E-04 | -3.60378E-05 | -1.51518E-06 | 0 |
| 10 | 2.233 | 3.88532E-04 | -7.90831E-06 | -2.2224E-05 | 2.80129E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.8 | mm | 0.0232 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 11.5 | mm | 0.046 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0888 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.58 | mm | 0.03 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.58 | mm | 0.03 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.58 | mm | 0.03 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
