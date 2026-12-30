# Zoom lens, 8 elements, 100 to 197.96 mm

- lens: US4400064A/example-1
- source: US4400064A
- example: Example 1, in text.md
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
| 1 | 100 | not given | 42 | 132.53 | 149.199176 |
| 2 | 122.45 | not given | not given | 86.5 | 165.910722 |
| 3 | 197.96 | not given | 23 | 8.29 | 222.129302 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 425.8 | 11.42 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 94.63 | 28.32 | air |  |
| 3 | 361.32 | 11.42 | 1.6223 / 53.2 | element 2 |
| 4 | 89.35 | 24.28 | air |  |
| 5 | 107.94 | 15.21 | 1.69895 / 30.1 | element 3 |
| 6 | 219.51 | d6 | air |  |
| 7 | 197.52 | 13.04 | 1.60311 / 60.7 | element 4 |
| 8 | -810.51 | 0.61 | air |  |
| 9 | 89.71 | 11.31 | 1.51633 / 64.1 | element 5 |
| 10 | 291.27 | 11.84 | air |  |
| 11 | 94.53 | 10.28 | 1.51633 / 64.1 | element 6 |
| 12 | 298.44 | 4.79 | air |  |
| 13 | -309.51 | 16.58 | 1.80518 / 25.4 | element 7 |
| 14 | 76.61 | 5.07 | air |  |
| 15 | 459.96 | 12.73 | 1.6668 / 33 | element 8 |
| 16 | -104.06 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.8766E-08 | 6.5551E-13 | 2.4475E-17 | -3.4041E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 122.45 | mm | 0.49 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 197.96 | mm | 0.792 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives 84 to 46 degrees for Examples 1 to 5 together.
- The patent also prints a term D' = 3.5180 x 10^-19. The formula is a picture, so its power is not
  known; probably it is 9. It is missing here. It would move the surface by less than 0.001 mm.
