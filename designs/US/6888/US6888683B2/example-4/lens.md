# Zoom lens, 8 elements, 6.75 to 17.62 mm, f/2.88 to 4.9

- lens: US6888683B2/example-4
- source: US6888683B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.75 to 17.62
- f_number: 2.88 to 4.9
- half_field_deg: 34 to 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera". It has 8 elements and
2 aspheric surfaces. The focal length is 6.75 to 17.62 mm at f/2.88 to 4.9, with a half field of 34
to 14.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 6.75 | 2.88 | 34 | 15.37 | 3.91 | 2.36 | 1.620546 |
| 2 | 12.08 | not given | not given | 6.05 | 3.9 | 8.65 | 1.619567 |
| 3 | 17.62 | 4.9 | 14.5 | 2.3 | 3.52 | 15.32 | 1.62296 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.033 | 1.5 | 1.80238 / 40.8 | element 1 |
| 2 | 5.336 | 2.15 | air | asphere |
| 3 | 9.867 | 2.14 | 1.846659 / 23.8 | element 2 |
| 4 | 27.614 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 7.073 | 2 | 1.696797 / 55.5 | element 3 |
| 7 | -49.011 | 0.2 | air |  |
| 8 | 13.188 | 2.25 | 1.7433 / 49.2 | element 4, asphere |
| 9 | -6.389 | 0.7 | 1.749497 / 35.3 | element 5 |
| 10 | 5.043 | d10 | air |  |
| 11 | 181.307 | 0.6 | 1.698947 / 30.1 | element 6 |
| 12 | 16.719 | 1.8 | 1.696797 / 55.5 | element 7 |
| 13 | -30.566 | d13 | air |  |
| 14 | 18 | 2 | 1.513275 / 57 | element 8 |
| 15 | -53.888 | 1.5 | air |  |
| 16 | infinity | 3.1 | 1.51633 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.24318 | 4.73453E-04 | 9.28313E-07 | -2.12052E-08 | 1.11929E-10 |
| 8 | 0.209553 | -5.19937E-04 | -5.60937E-06 | -1.03207E-06 | 4.79022E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.75 | mm | 0.027 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 12.08 | mm | 0.0483 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 17.62 | mm | 0.0705 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
