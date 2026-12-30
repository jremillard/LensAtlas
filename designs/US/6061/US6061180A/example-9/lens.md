# Zoom lens, 17 elements, 28.78 to 131.95 mm

- lens: US6061180A/example-9
- source: US6061180A
- example: Example 9, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.78 to 131.95
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 17 elements and 2 aspheric
surfaces. The focal length is 28.78 to 131.95 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d16 | d19 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.78 | not given | not given | 2.5 | 18.5 | 1 | 1 | 10 | 42.009764 |
| 2 | 56.36 | not given | not given | 17.48 | 10.78 | 5.28 | 5.47 | 5.53 | 46.468157 |
| 3 | 131.95 | not given | not given | 34.67 | 1.93 | 8.67 | 9.74 | 1.26 | 50.718844 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.764 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 59.497 | 9.2 | 1.6968 / 55.5 | element 2 |
| 3 | -4592.122 | 0.2 | air |  |
| 4 | 46.818 | 6 | 1.713 / 53.8 | element 3 |
| 5 | 102.324 | d5 | air |  |
| 6 | 72.354 | 1.2 | 1.83481 / 42.7 | element 4 |
| 7 | 14.889 | 6.9 | air |  |
| 8 | -61.033 | 1.1 | 1.804 / 46.6 | element 5 |
| 9 | 45.05 | 0.2 | air |  |
| 10 | 26.913 | 5.2 | 1.84666 / 23.8 | element 6 |
| 11 | -35.623 | 0.6 | air |  |
| 12 | -28.762 | 1.1 | 1.83481 / 42.7 | element 7 |
| 13 | 170.557 | d13 | air |  |
| 14 | 28.352 | 1 | 1.834 / 37.2 | element 8 |
| 15 | 17.403 | 4 | 1.58313 / 59.4 | element 9 |
| 16 | -39.675 | d16 | air | asphere |
| 17 | 34.251 | 3.8 | 1.51633 / 64.2 | element 10 |
| 18 | -19.229 | 1 | 1.84666 / 23.8 | element 11 |
| 19 | -69.648 | d19 | air |  |
| 20 | -722.481 | 2.5 | 1.84666 / 23.8 | element 12 |
| 21 | -27.376 | 1 | 1.6516 / 58.5 | element 13 |
| 22 | 28.441 | 2.4 | air |  |
| 23 | -29.261 | 1 | 1.834 / 37.2 | element 14 |
| 24 | -105.646 | d24 | air |  |
| 25 | 66.231 | 8.2 | 1.6968 / 55.5 | element 15 |
| 26 | -28.677 | 0.2 | air | asphere |
| 27 | 108.469 | 3.9 | 1.60311 / 60.7 | element 16 |
| 28 | -102.777 | 3.8 | air |  |
| 29 | -27.6 | 2 | 1.84666 / 23.8 | element 17 |
| 30 | -69.072 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -3.16969E-06 | 1.00679E-08 | -4.1218E-10 | 3.59446E-12 |
| 26 | 0 | 3.60688E-06 | 4.0826E-09 | -6.90124E-12 | 7.59334E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.78 | mm | 0.115 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 56.36 | mm | 0.225 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 131.95 | mm | 0.528 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
