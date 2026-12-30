# Zoom lens, 13 elements, 6.6 to 64.6 mm, f/3.61 to 5.67

- lens: US7894135B2/example-4
- source: US7894135B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.6 to 64.6
- f_number: 3.61 to 5.67
- half_field_deg: 26.9 to 2.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the lens". It has 13 elements and 2 aspheric surfaces. The focal length is 6.6 to 64.6 mm
at f/3.61 to 5.67, with a half field of 26.9 to 2.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.6 | 3.61 | 26.9 | 0.7 | 20.08 | 1.5 | 6.73 | 5.62 | 1.511157 |
| 2 | 31.9 | not given | not given | 14.46 | 3.81 | 4 | 4.97 | 7.38 | 1.520847 |
| 3 | 64.6 | 5.67 | 2.95 | 19.3 | 1.48 | 1.5 | 9.69 | 2.66 | 1.519171 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.924 | 1.3 | 1.805181 / 25.4 | element 1 |
| 2 | 21.055 | 4 | 1.496999 / 81.5 | element 2 |
| 3 | -248.176 | 0.1 | air |  |
| 4 | 20.377 | 2.4 | 1.603112 / 60.6 | element 3 |
| 5 | 56.51 | d5 | air |  |
| 6 | 43.312 | 0.7 | 1.882997 / 40.8 | element 4 |
| 7 | 5.928 | 2.91 | air |  |
| 8 | -30.329 | 0.6 | 1.696797 / 55.5 | element 5 |
| 9 | 19.619 | 0.4 | air |  |
| 10 | 10.895 | 1.7 | 1.92286 / 18.9 | element 6 |
| 11 | 27.754 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 10.298 | 2 | 1.6935 / 53.2 | element 7 |
| 14 | -33.4 | 2.99 | air | asphere |
| 15 | 61.357 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 8.105 | 0.18 | air |  |
| 17 | 11.585 | 2.1 | 1.603112 / 60.6 | element 9 |
| 18 | -13.897 | d18 | air |  |
| 19 | -22.957 | 1 | 1.496999 / 81.5 | element 10 |
| 20 | 8.619 | 0.1 | 1.51421 / 51.4 | element 11 |
| 21 | 9.116 | d21 | air | asphere |
| 22 | 13.128 | 2.9 | 1.804 / 46.6 | element 12 |
| 23 | -18.78 | 0.6 | 1.92286 / 18.9 | element 13 |
| 24 | -51.178 | d24 | air |  |
| 25 | infinity | 1 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -154.303 | -2.55352E-04 | 2.38816E-05 | -6.81134E-07 |
| 21 | -1.64957 | 8.28444E-05 | 3.31601E-06 | -1.15059E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.6 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 31.9 | mm | 0.128 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 64.6 | mm | 0.258 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
