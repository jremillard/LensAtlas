# Zoom lens, 11 elements, 5.5 to 52.42 mm, f/2.88 to 4.33

- lens: US7688519B2/example-3
- source: US7688519B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 52.42
- f_number: 2.88 to 4.33
- half_field_deg: 33 to 3.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.5 to 52.42 mm
at f/2.88 to 4.33, with a half field of 33 to 3.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d14 | d20 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.88 | 33 | 1.37 | 7.41 | 9.08 | 6.29 | 5.5 | 0.495486 |
| 2 | 10.04 | not given | not given | 4.41 | 1.08 | 7 | 12.82 | 7.37 | 0.498111 |
| 3 | 52.42 | 4.33 | 3.9 | 18.2 | 1.31 | 0.52 | 23.4 | 3.05 | 0.490969 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.191 | 1.3 | 1.805181 / 25.4 | element 1 |
| 2 | 20.205 | 4.1 | 1.496999 / 81.5 | element 2 |
| 3 | 259.345 | 0.15 | air |  |
| 4 | 21.276 | 2.75 | 1.603112 / 60.6 | element 3 |
| 5 | 78.535 | d5 | air |  |
| 6 | -38.339 | 0.65 | 1.882997 / 40.8 | element 4, asphere |
| 7 | 6.774 | 2.6 | air |  |
| 8 | infinity | 8.8 | 2.0033 / 28.3 |  |
| 9 | infinity | 0.09 | air |  |
| 10 | -313577.572 | 0.55 | 1.696797 / 55.5 | element 5 |
| 11 | 17.444 | 0.39 | air |  |
| 12 | 15.058 | 1.25 | 1.92286 / 18.9 | element 6 |
| 13 | 49.91 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 10.461 | 2.5 | 1.693501 / 53.2 | element 7, asphere |
| 16 | -49.586 | 3.12 | air |  |
| 17 | 16.304 | 0.55 | 1.92286 / 18.9 | element 8 |
| 18 | 8.102 | 1.15 | air |  |
| 19 | 44.623 | 1.2 | 1.603112 / 60.6 | element 9 |
| 20 | -43.22 | d20 | air |  |
| 21 | 14.688 | 3.25 | 1.603112 / 60.6 | element 10 |
| 22 | -17.248 | 0.3 | air |  |
| 23 | -16.503 | 0.55 | 1.92286 / 18.9 | element 11 |
| 24 | -28.734 | d24 | air |  |
| 25 | infinity | 2 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 13.7463 | 3.1682E-04 | -3.27593E-06 | 1.36507E-08 | 9.33347E-10 | -1.60821E-11 |
| 15 | 1.2461 | -2.8643E-04 | -1.26083E-06 | -1.15832E-07 | 1.34362E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 10.04 | mm | 0.0402 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 52.42 | mm | 0.21 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
