# Zoom lens, 7 elements, 100 to 188.89 mm

- lens: US4400064A/example-6
- source: US4400064A
- example: Example 6, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 188.89
- f_number: not given
- half_field_deg: 31 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and one
aspheric surface. The focal length is 100 to 188.89 mm, with a half field of 31 to 17.5 degrees. The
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

| position | focal length | F-number | half field (deg) | d4 | d14 |
|---|---|---|---|---|---|
| 1 | 100 | not given | 31 | 107.75 | 119.589514 |
| 2 | 138.89 | not given | not given | 45.6 | 142.427805 |
| 3 | 188.89 | not given | 17.5 | 3.29 | 171.799598 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4436.31 | 7.77 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 60.31 | 25.88 | air |  |
| 3 | 76.34 | 11.11 | 1.69895 / 30.1 | element 2 |
| 4 | 101.73 | d4 | air |  |
| 5 | 114.96 | 7.25 | 1.60311 / 60.7 | element 3 |
| 6 | -1134.03 | 0.41 | air |  |
| 7 | 61.64 | 8.8 | 1.51633 / 64.1 | element 4 |
| 8 | 156.63 | 7.61 | air |  |
| 9 | 69.76 | 6.45 | 1.51633 / 64.1 | element 5 |
| 10 | 113.31 | 7.01 | air |  |
| 11 | 3831.77 | 5.29 | 1.80518 / 25.4 | element 6 |
| 12 | 49.81 | 10.73 | air |  |
| 13 | 168.11 | 6.77 | 1.6668 / 33 | element 7 |
| 14 | -140.86 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.0226E-08 | 1.4296E-11 | 1.2576E-16 | -7.1533E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 138.89 | mm | 0.556 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 188.89 | mm | 0.756 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives 62 to 35 degrees for Examples 6 and 7 together.
- The patent also prints a term D' = -9.5006 x 10^-18. The formula is a picture, so its power is not
  known; probably it is 9. It is missing here. It would move the surface by less than 0.001 mm.
