# Zoom lens, 8 elements, 100 to 197.96 mm

- lens: US4400064A/example-2
- source: US4400064A
- example: Example 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 197.96
- f_number: not given
- half_field_deg: 42 to 23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 8 elements and one
aspheric surface. The focal length is 100 to 197.96 mm, with a half field of 42 to 23 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 100 | not given | 42 | 130.15 | 148.590914 |
| 2 | 122.45 | not given | not given | 84.12 | 165.302282 |
| 3 | 197.96 | not given | 23 | 5.91 | 221.516219 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 489.73 | 11.42 | 1.49171 / 57.4 | element 1 |
| 2 | 90.63 | 24.62 | air | asphere |
| 3 | 325.59 | 11.42 | 1.6223 / 53.2 | element 2 |
| 4 | 86.25 | 23.05 | air |  |
| 5 | 108.55 | 16.2 | 1.69895 / 30.1 | element 3 |
| 6 | 249.67 | d6 | air |  |
| 7 | 198.49 | 12.74 | 1.60311 / 60.7 | element 4 |
| 8 | -996.01 | 0.61 | air |  |
| 9 | 87.16 | 11.38 | 1.51633 / 64.1 | element 5 |
| 10 | 299.22 | 11.84 | air |  |
| 11 | 93.11 | 11.27 | 1.51633 / 64.1 | element 6 |
| 12 | 379.29 | 3.48 | air |  |
| 13 | -285.28 | 16.58 | 1.80518 / 25.4 | element 7 |
| 14 | 74.83 | 5.24 | air |  |
| 15 | 658.02 | 15.5 | 1.6668 / 33 | element 8 |
| 16 | -98.59 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -7.7969E-08 | -1.576E-11 | 1.251E-15 | -4.8487E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 122.45 | mm | 0.49 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 197.96 | mm | 0.792 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives 84 to 46 degrees for Examples 1 to 5 together.
- The patent also prints a term D' = 1.9440 x 10^-18. The formula is a picture, so its power is not
  known; probably it is 9. It is missing here. It would move the surface by less than 0.001 mm.
