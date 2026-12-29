# Zoom lens, 8 elements, 100 to 188.9 mm, f/3.6 to 4.6

- lens: US5270866A/example-3
- source: US5270866A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100 to 188.9
- f_number: 3.6 to 4.6
- half_field_deg: 31 to 17.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 8 elements and 3
aspheric surfaces. The focal length is 100 to 188.9 mm at f/3.6 to 4.6, with a half field of 31 to
17.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 100 | 3.6 | 31 | 44.65 | 37.12 | 28.275093 |
| 2 | 138.9 | not given | not given | 24.72 | 25.67 | 59.639874 |
| 3 | 188.9 | 4.6 | 17.65 | 2.22 | 24.36 | 83.406008 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1131.44 | 4.72 | 1.744 / 44.7 | element 1 |
| 2 | 56.3 | 4.14 | air | asphere |
| 3 | 55.18 | 10.89 | 1.72825 / 28.5 | element 2 |
| 4 | 129.37 | d4 | air |  |
| 5 | 60.65 | 9 | 1.51633 / 64.1 | element 3 |
| 6 | -203.85 | 0.42 | air |  |
| 7 | 44.05 | 8.07 | 1.51633 / 64.1 | element 4 |
| 8 | 391.18 | 2.1 | air |  |
| 9 | -174.84 | 11.66 | 1.80518 / 25.4 | element 5 |
| 10 | 45.49 | 2.97 | air |  |
| 11 | 112.71 | 5.7 | 1.72825 / 28.5 | element 6, asphere |
| 12 | -106.08 | d12 | air |  |
| 13 | -81.5 | 10.26 | 1.58347 / 30.2 | element 7 |
| 14 | -49.51 | 10.87 | air | asphere |
| 15 | -36.37 | 4.17 | 1.60311 / 60.7 | element 8 |
| 16 | -212.41 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.807E-07 | 1.084E-10 | 1.499E-14 | 8.132E-18 |
| 11 | 0 | -8.093E-08 | -9.622E-11 | -2.517E-14 | 9.869E-16 |
| 14 | 0 | 6.544E-08 | 1.41E-10 | -1.246E-13 | -2.454E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100 | mm | 0.4 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 138.9 | mm | 0.556 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 188.9 | mm | 0.756 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text prints a full angle of 6.20 degrees for the short end, a misprint of 62.0: the other
  examples with the same focal length have 62.0.
