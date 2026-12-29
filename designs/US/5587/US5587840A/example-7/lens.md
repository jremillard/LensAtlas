# Zoom lens, 7 elements, 36 to 101.53 mm, f/5.7 to 9.06

- lens: US5587840A/example-7
- source: US5587840A
- example: Example 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.53
- f_number: 5.7 to 9.06
- half_field_deg: 31 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 7 elements and 2 aspheric
surfaces. The focal length is 36 to 101.53 mm at f/5.7 to 9.06, with a half field of 31 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 5.7 | 31 | 1.78 | 2.85 | 12.1 | 10.036166 |
| 2 | 58.37 | not given | not given | 5.03 | 7.38 | 8.06 | 25.114866 |
| 3 | 101.53 | 9.06 | 12.05 | 9.48 | 13.12 | 4.76 | 52.032645 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 129.613 | 3.31 | 1.48749 / 70.2 | element 1 |
| 2 | -41.987 | 0.15 | air |  |
| 3 | -36.65 | 1.2 | 1.846659 / 23.8 | element 2 |
| 4 | -442.148 | d4 | air |  |
| 5 | 15.233 | 2.56 | 1.728249 / 28.5 | element 3 |
| 6 | 25.305 | 2.5 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -11.94 | 1 | 1.834 / 37.2 | element 4 |
| 9 | -27.182 | 0.2 | air |  |
| 10 | 33.385 | 3.53 | 1.48749 / 70.2 | element 5 |
| 11 | -19.908 | 0.1 | air |  |
| 12 | -195.732 | 3.5 | 1.583126 / 59.4 | element 6 |
| 13 | -15.817 | d13 | air | asphere |
| 14 | -9.897 | 1.5 | 1.66532 / 55.4 | element 7, asphere |
| 15 | -116.419 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -3.47709 | -8.3996E-06 | -4.78226E-08 | 1.24395E-08 | -5.55459E-11 |
| 14 | -0.548363 | 1.19084E-04 | -5.86041E-07 | 7.76439E-09 | -3.09727E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 58.37 | mm | 0.233 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 101.53 | mm | 0.406 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
