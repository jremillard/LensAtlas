# Zoom lens, 10 elements, 28.84 to 102.9 mm, f/4.33 to 9.06

- lens: US6028716A/lens-table-8
- source: US6028716A
- example: Lens table 8, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 102.9
- f_number: 4.33 to 9.06
- half_field_deg: 36.9 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 3 aspheric
surfaces. The focal length is 28.84 to 102.9 mm at f/4.33 to 9.06, with a half field of 36.9 to 11.9
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d13 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.33 | 36.9 | 8.25 | 3.89 | 2.44 | 7.56 | 6.63702 |
| 2 | 54.48 | not given | not given | 5.09 | 6.21 | 4.74 | 2.56 | 25.928687 |
| 3 | 102.9 | 9.06 | 11.9 | 1.03 | 7.23 | 6.03 | 0.97 | 57.821383 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -74.16 | 1.1 | 1.77249 / 49.6 | element 1, asphere |
| 2 | 20.25 | 1.12 | air |  |
| 3 | 26.77 | 2.2 | 1.84665 / 23.8 | element 2 |
| 4 | 62.61 | d4 | air |  |
| 5 | 14.84 | 1.8 | 1.80609 / 41 | element 3 |
| 6 | 17.26 | 4.1 | 1.58913 / 61.2 | element 4 |
| 7 | -19.94 | 1 | 1.84665 / 23.8 | element 5 |
| 8 | -39.89 | d8 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | -19.68 | 1.2 | 1.80518 / 25.4 | element 6, asphere |
| 11 | -75.03 | d11 | air |  |
| 12 | -5905.34 | 4.3 | 1.73077 / 40.6 | element 7 |
| 13 | -15.04 | d13 | air | asphere |
| 14 | -55.39 | 1.2 | 1.77249 / 49.6 | element 8 |
| 15 | 39.93 | 2.29 | air |  |
| 16 | 37.23 | 3 | 1.69894 / 30.1 | element 9 |
| 17 | 152.45 | 3 | air |  |
| 18 | -41.23 | 1.5 | 1.77249 / 49.6 | element 10 |
| 19 | 91.48 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.135 | -3.125E-06 | -2.57E-08 | -3.97E-11 |
| 10 | 3.77316 | -8.28E-05 | -4.129E-07 | -1.164E-08 |
| 13 | -2.97836 | -1E-04 | 2.62E-07 | -1.139E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Lens table 8 in text.md |
| f_2 | focal length | position 2 | 54.48 | mm | 0.218 | printed | lens table of Lens table 8 in text.md |
| f_3 | focal length | position 3 | 102.9 | mm | 0.412 | printed | lens table of Lens table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
