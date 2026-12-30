# Zoom lens, 8 elements, 100 to 197.96 mm

- lens: US4400064A/example-3
- source: US4400064A
- example: Example 3, in text.md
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
| 1 | 100 | not given | 42 | 130.38 | 148.61301 |
| 2 | 122.45 | not given | not given | 84.35 | 165.326867 |
| 3 | 197.96 | not given | 23 | 6.14 | 221.554832 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 261.4 | 11.42 | 1.6223 / 53.2 | element 1 |
| 2 | 87.03 | 35.11 | air |  |
| 3 | 471.85 | 11.42 | 1.49171 / 57.4 | element 2, asphere |
| 4 | 92.09 | 22.02 | air |  |
| 5 | 108.13 | 14.48 | 1.69895 / 30.1 | element 3 |
| 6 | 207.57 | d6 | air |  |
| 7 | 195.46 | 14.22 | 1.60311 / 60.7 | element 4 |
| 8 | -844.45 | 0.61 | air |  |
| 9 | 88.11 | 12.98 | 1.51633 / 64.1 | element 5 |
| 10 | 317.68 | 11.84 | air |  |
| 11 | 95.31 | 9.98 | 1.51633 / 64.1 | element 6 |
| 12 | 248.95 | 4.36 | air |  |
| 13 | -309.21 | 16.58 | 1.80518 / 25.4 | element 7 |
| 14 | 76 | 4.91 | air |  |
| 15 | 389.82 | 10.7 | 1.6668 / 33 | element 8 |
| 16 | -106.36 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.5411E-08 | 4.7198E-12 | 7.4957E-17 | 6.6832E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 122.45 | mm | 0.49 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 197.96 | mm | 0.792 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives 84 to 46 degrees for Examples 1 to 5 together.
- The patent also prints a term D' = 1.1162 x 10^-18. The formula is a picture, so its power is not
  known; probably it is 9. It is missing here. It would move the surface by less than 0.001 mm.
