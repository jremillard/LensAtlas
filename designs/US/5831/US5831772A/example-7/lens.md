# Zoom lens, 9 elements, 39.22 to 104.48 mm, f/3.8 to 8.2

- lens: US5831772A/example-7
- source: US5831772A
- example: Example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.22 to 104.48
- f_number: 3.8 to 8.2
- half_field_deg: 28.9 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 9 elements and one
aspheric surface. The focal length is 39.22 to 104.48 mm at f/3.8 to 8.2, with a half field of 28.9
to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39.22 | 3.8 | 28.9 | 3 | 11.92 | 7.111055 |
| 2 | 65.2 | not given | not given | 8.07 | 5.49 | 25.56384 |
| 3 | 104.48 | 8.2 | 11.7 | 16.62 | 1.14 | 47.873387 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.91 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 25.67 | 0.5 | air |  |
| 3 | 21.51 | 2.5 | 1.48749 / 70.2 | element 2 |
| 4 | 385.5 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -15.09 | 1.2 | 1.51633 / 64.2 | element 3 |
| 7 | 262.7 | 6.4 | 1.6398 / 34.5 | element 4 |
| 8 | -21.33 | 5 | air |  |
| 9 | 73.52 | 5.1 | 1.58313 / 59.4 | element 5, asphere |
| 10 | -11.56 | 1.1 | 1.84666 / 23.9 | element 6 |
| 11 | -19.76 | d11 | air |  |
| 12 | -33.37 | 2.3 | 1.84666 / 23.8 | element 7 |
| 13 | -20.92 | 0.12 | air |  |
| 14 | -37.64 | 1.4 | 1.713 / 53.8 | element 8 |
| 15 | 283.02 | 5 | air |  |
| 16 | -16.74 | 1.7 | 1.713 / 53.8 | element 9 |
| 17 | -112.18 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 0 | -7.724E-06 | 1.957E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.22 | mm | 0.157 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 65.2 | mm | 0.261 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 104.48 | mm | 0.418 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
