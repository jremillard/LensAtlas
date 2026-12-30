# Projection zoom lens, 16 elements, 17.07 to 22.19 mm, f/2.6

- lens: US10012815B2/example-3
- source: US10012815B2
- example: Example 3, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 17.07 to 22.19
- f_number: 2.6
- half_field_deg: 38.3 to 31.3
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Projection optical system and projection type
display apparatus using the same". It has 16 elements with 3 aspheric surfaces. The focal length is
17.07 to 22.19 mm at f/2.6, with a half field of 38.3 to 31.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use
  F/2.6 for drawings.
- Field: image heights up to 13.54.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d11 | d13 | d15 | d16 | d19 | d22 | d27 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 17.07 | 2.6 | 38.3 | 15 | 9.807 | 73.692 | 1 | 15.65 | 10.771 | 2 | 3.431 | 1.771 | 1534 |
| 2 | not given | 2.6 | not given | 15 | 9.807 | 56.695 | 6.781 | 21.913 | 6.785 | 2 | 4.256 | 9.887 | 1534 |
| 3 | 22.19 | 2.6 | 31.3 | 15 | 9.807 | 40.92 | 13.643 | 27.244 | 1.5 | 4.428 | 4.115 | 16.467 | 1534 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 281.0701 | 4.5 | 1.51633 / 64.14 | asphere |
| 2 | 89.9997 | d2 | air | asphere |
| 3 | 69.5903 | 2.6 | 1.713 / 53.87 | asphere |
| 4 | 28.198 | 15 | air |  |
| 5 | -50.324 | 2 | 1.497 / 81.54 |  |
| 6 | 54.6731 | d6 | air |  |
| 7 | -162.0133 | 2 | 1.744 / 44.79 |  |
| 8 | 170.5988 | 6.32 | air |  |
| 9 | 111.3648 | 2.3 | 1.92286 / 20.88 |  |
| 10 | 62.4022 | 11.2 | 1.673 / 38.15 |  |
| 11 | -54.563 | d11 | air |  |
| 12 | 67.2229 | 3.3 | 1.58913 / 61.13 |  |
| 13 | 139.6246 | d13 | air |  |
| 14 | 82.4854 | 3.6 | 1.80518 / 25.46 |  |
| 15 | 3012.0525 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 10000 | 3.7 | 1.51633 / 64.14 |  |
| 18 | -37.303 | 1.3 | 1.90366 / 31.31 |  |
| 19 | -62.0826 | d19 | air |  |
| 20 | -699.1085 | 1.2 | 1.90366 / 31.31 |  |
| 21 | 28.2983 | 5.9 | 1.51633 / 64.14 |  |
| 22 | -52.6089 | d22 | air |  |
| 23 | -25.8871 | 1.3 | 1.90366 / 31.31 |  |
| 24 | 66.3159 | 5.75 | 1.51633 / 64.14 |  |
| 25 | -48.8725 | 1.16 | air |  |
| 26 | 214.0115 | 8.75 | 1.497 / 81.54 |  |
| 27 | -29.8524 | d27 | air |  |
| 28 | 88.4603 | 5 | 1.80809 / 22.76 |  |
| 29 | -217.2189 | 5 | air |  |
| 30 | infinity | 37 | 1.51633 / 64.14 | plane plate |
| 31 | infinity | 4 | air |  |
| 32 | infinity | 19.5 | 1.80518 / 25.43 | plane plate |
| 33 | infinity | 6.52 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.2562E-06 | -1.3734E-09 | 7.3466E-13 | -2.4597E-16 | 4.1909E-20 |
| 2 | 0 | 1.516E-07 | -1.5062E-10 | -6.6596E-14 | -5.1488E-18 | 1.3933E-20 |
| 3 | 0 | -2.8023E-06 | 1.0718E-09 | 5.2307E-13 | -1.2994E-15 | 7.2947E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.07 | mm | 0.0683 | printed | Table 3 |
| f_3 | focal length | position 3 | 22.19 | mm | 0.0888 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field, F-number: the patent prints one F-number, 2.6, and an image circle of 27.08 for all
  positions.
- The space behind surface 8 is called variable in the table, but no value is printed for it. It was
  found by calculation: with 6.32 the printed focal lengths of 17.07 and 22.19 and the printed image
  distance of 6.52 come out at all three zoom positions, to 0.05.
- The table was read by an AI from the text of the patent and traced before it was taken.
