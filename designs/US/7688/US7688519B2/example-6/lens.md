# Zoom lens, 13 elements, 5.96 to 56.29 mm, f/2.88 to 4.33

- lens: US7688519B2/example-6
- source: US7688519B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.96 to 56.29
- f_number: 2.88 to 4.33
- half_field_deg: 30.9 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 5 aspheric surfaces. The focal length is 5.96 to 56.29
mm at f/2.88 to 4.33, with a half field of 30.9 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 | d19 | d25 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.96 | 2.88 | 30.9 | 0.89 | 11.21 | 5.31 | 7.28 | 6.48 | 0.506326 |
| 2 | 14.41 | not given | not given | 8.94 | 4.43 | 2.98 | 13.42 | 9.45 | 0.509572 |
| 3 | 56.29 | 4.33 | 3.6 | 21.33 | 1.59 | 0.5 | 23.77 | 4.43 | 0.515161 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.647 | 1.3 | 1.805181 / 25.4 | element 1 |
| 2 | 24.776 | 0.3 | air |  |
| 3 | 24.729 | 3.85 | 1.496999 / 81.5 | element 2 |
| 4 | -1819.468 | 0.18 | air |  |
| 5 | 25.226 | 2.6 | 1.603112 / 60.6 | element 3 |
| 6 | 85.013 | d6 | air |  |
| 7 | 187.241 | 0.65 | 1.882997 / 40.8 | element 4, asphere |
| 8 | 23.495 | 0.73 | air | asphere |
| 9 | 54.316 | 0.5 | 1.804 / 46.6 | element 5 |
| 10 | 9.542 | 2 | air |  |
| 11 | infinity | 8.8 | 1.772499 / 49.6 |  |
| 12 | infinity | 0.09 | air |  |
| 13 | -1809.11 | 0.55 | 1.772499 / 49.6 | element 6 |
| 14 | 8.867 | 0.48 | air |  |
| 15 | 9.23 | 1.25 | 1.92286 / 18.9 | element 7 |
| 16 | 17.967 | d16 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 12.643 | 1 | 1.804 / 46.6 | element 8, asphere |
| 19 | 21.424 | d19 | air |  |
| 20 | 6.54 | 2 | 1.693501 / 53.2 | element 9, asphere |
| 21 | 15.018 | 0.3 | air | asphere |
| 22 | 13.969 | 0.8 | 1.84666 / 23.9 | element 10 |
| 23 | 6.103 | 1.4 | air |  |
| 24 | 25.356 | 1.7 | 1.603112 / 60.6 | element 11 |
| 25 | -19.863 | d25 | air |  |
| 26 | 17.751 | 2.2 | 1.5924 / 68.3 | element 12 |
| 27 | -20.963 | 0.3 | air |  |
| 28 | -24.643 | 0.55 | 1.92286 / 18.9 | element 13 |
| 29 | -94.323 | d29 | air |  |
| 30 | infinity | 2 | 1.51633 / 64.1 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | -5545.14 | 1.80276E-04 | -3.57488E-06 | -2.89965E-08 | 8.70855E-10 | -2.2323E-12 |
| 8 | 4.44124 | 7.32601E-06 | 9.77828E-07 | -2.28142E-07 | 3.12445E-09 | 0 |
| 18 | -1.10241 | 1.90002E-05 | 1.54841E-06 | -1.64938E-07 | 0 | 0 |
| 20 | 0.492528 | -2.78882E-04 | -8.40554E-06 | -5.04028E-07 | 2.05188E-08 | 0 |
| 21 | 2.31497 | 1.01149E-04 | -4.11221E-06 | -4.657E-07 | 5.77391E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.96 | mm | 0.0238 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 14.41 | mm | 0.0576 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 56.29 | mm | 0.225 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
