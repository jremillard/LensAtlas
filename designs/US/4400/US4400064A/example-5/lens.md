# Zoom lens, 8 elements, 100 to 197.96 mm

- lens: US4400064A/example-5
- source: US4400064A
- example: Example 5, in text.md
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
| 1 | 100 | not given | 42 | 129.08 | 148.412084 |
| 2 | 122.45 | not given | not given | 83.05 | 165.127491 |
| 3 | 197.96 | not given | 23 | 4.85 | 221.352447 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 533.52 | 11.42 | 1.49171 / 57.4 | element 1 |
| 2 | 90.51 | 28.45 | air | asphere |
| 3 | 386.78 | 11.42 | 1.49171 / 57.4 | element 2 |
| 4 | 84.96 | 24.9 | air |  |
| 5 | 107.91 | 15.73 | 1.69895 / 30.1 | element 3 |
| 6 | 204.89 | d6 | air |  |
| 7 | 198.56 | 9.92 | 1.60311 / 60.7 | element 4 |
| 8 | -997.17 | 0.61 | air |  |
| 9 | 87.26 | 12.14 | 1.51633 / 64.1 | element 5 |
| 10 | 291.14 | 11.84 | air |  |
| 11 | 94.15 | 11.49 | 1.51633 / 64.1 | element 6 |
| 12 | 359.69 | 3.83 | air |  |
| 13 | -295.94 | 16.58 | 1.80518 / 25.4 | element 7 |
| 14 | 74.85 | 5.18 | air |  |
| 15 | 616.99 | 14.22 | 1.6668 / 33 | element 8 |
| 16 | -99.5 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -7.1862E-08 | -1.393E-11 | 1.276E-15 | -4.8728E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 122.45 | mm | 0.49 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 197.96 | mm | 0.792 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives 84 to 46 degrees for Examples 1 to 5 together.
- The patent also prints a term D' = 1.9398 x 10^-18. The formula is a picture, so its power is not
  known; probably it is 9. It is missing here. It would move the surface by less than 0.001 mm.
