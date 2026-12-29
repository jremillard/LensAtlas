# Zoom lens, 8 elements, 6.75 to 17.62 mm, f/2.88 to 4.9

- lens: US6888683B2/example-7
- source: US6888683B2
- example: Example 7, in text.md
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

| position | focal length | F-number | half field (deg) | d4 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 6.75 | 2.88 | 34 | 15.54 | 2.54 | 1.632369 |
| 2 | 12.18 | not given | not given | 5.98 | 8.83 | 1.645456 |
| 3 | 17.62 | 4.9 | 14.5 | 2.32 | 15.12 | 1.66014 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.703 | 1.5 | 1.80238 / 40.8 | element 1 |
| 2 | 5.363 | 2.11 | air | asphere |
| 3 | 9.804 | 2.14 | 1.846659 / 23.8 | element 2 |
| 4 | 27.456 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 7.081 | 2 | 1.696797 / 55.5 | element 3 |
| 7 | -50.257 | 0.2 | air |  |
| 8 | 13.209 | 2.24 | 1.7433 / 49.2 | element 4, asphere |
| 9 | -6.336 | 0.7 | 1.749497 / 35.3 | element 5 |
| 10 | 5.058 | 3.54 | air |  |
| 11 | 193.35 | 0.6 | 1.698947 / 30.1 | element 6 |
| 12 | 17.363 | 1.85 | 1.696797 / 55.5 | element 7 |
| 13 | -30.373 | d13 | air |  |
| 14 | 18 | 2 | 1.513275 / 57 | element 8 |
| 15 | -51.402 | 1.5 | air |  |
| 16 | infinity | 3.1 | 1.51633 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.05082 | 3.19014E-04 | 1.61194E-06 | -7.41175E-09 | -2.8542E-10 |
| 8 | 0.28469 | -5.17986E-04 | -5.72174E-06 | -1.00844E-06 | 4.79022E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.75 | mm | 0.027 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 12.18 | mm | 0.0487 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 17.62 | mm | 0.0705 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
