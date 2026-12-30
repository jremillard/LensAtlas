# Zoom lens, 11 elements, 5.82 to 65.24 mm, f/2.7 to 4.33

- lens: US7688519B2/example-2
- source: US7688519B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.82 to 65.24
- f_number: 2.7 to 4.33
- half_field_deg: 31.5 to 3.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.82 to 65.24
mm at f/2.7 to 4.33, with a half field of 31.5 to 3.13 degrees. The table gives 3 positions.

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
| 1 | 5.82 | 2.7 | 31.5 | 1.26 | 9.93 | 5.14 | 5.9 | 7.39 | 0.500925 |
| 2 | 11 | not given | not given | 4.95 | 4.45 | 2.26 | 10.79 | 10.87 | 0.499779 |
| 3 | 65.24 | 4.33 | 3.13 | 17.69 | 1.58 | 0.54 | 23.04 | 3.21 | 0.513201 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.692 | 1.3 | 1.805181 / 25.4 | element 1 |
| 2 | 20.116 | 4.5 | 1.496999 / 81.5 | element 2 |
| 3 | -551.357 | 0.15 | air |  |
| 4 | 20.561 | 2.8 | 1.603112 / 60.6 | element 3 |
| 5 | 69.415 | d5 | air |  |
| 6 | -31.487 | 0.65 | 1.882997 / 40.8 | element 4, asphere |
| 7 | 6.992 | 2.2 | air |  |
| 8 | infinity | 8.8 | 2.0033 / 28.3 |  |
| 9 | infinity | 0.15 | air |  |
| 10 | -537.45 | 0.55 | 1.696797 / 55.5 | element 5 |
| 11 | 13.348 | 0.4 | air |  |
| 12 | 12.639 | 1.35 | 1.92286 / 18.9 | element 6 |
| 13 | 39.135 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 10.503 | 2.3 | 1.6779 / 55.3 | element 7, asphere |
| 16 | -82.375 | 4.06 | air |  |
| 17 | 16.478 | 0.6 | 1.92286 / 18.9 | element 8 |
| 18 | 8.18 | 0.68 | air |  |
| 19 | 27.076 | 1.2 | 1.603112 / 60.6 | element 9 |
| 20 | -49.819 | d20 | air |  |
| 21 | 19.486 | 2.75 | 1.603112 / 60.6 | element 10 |
| 22 | -15.448 | 0.3 | air |  |
| 23 | -14.731 | 0.55 | 1.92286 / 18.9 | element 11 |
| 24 | -20.601 | d24 | air |  |
| 25 | infinity | 2 | 1.51633 / 64.1 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 8.21639 | 3.33593E-04 | -3.51908E-06 | 2.69097E-08 | 2.47456E-10 | -5.92604E-12 |
| 15 | -0.648043 | -4.60172E-05 | -5.73108E-06 | 6.34476E-07 | -2.26301E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.82 | mm | 0.0233 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 65.24 | mm | 0.261 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
