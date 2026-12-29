# Zoom lens, 9 elements, 39.14 to 105.77 mm, f/4.2 to 8.2

- lens: US5831772A/example-3
- source: US5831772A
- example: Example 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.14 to 105.77
- f_number: 4.2 to 8.2
- half_field_deg: 28.95 to 11.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 9 elements and one
aspheric surface. The focal length is 39.14 to 105.77 mm at f/4.2 to 8.2, with a half field of 28.95
to 11.55 degrees. The table gives 3 positions.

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
| 1 | 39.14 | 4.2 | 28.95 | 1.8 | 16.85 | 4.642736 |
| 2 | 64.62 | not given | not given | 8.14 | 8.76 | 21.87122 |
| 3 | 105.77 | 8.2 | 11.55 | 15.24 | 2.38 | 45.40776 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.46 | 1.2 | 1.80518 / 25.4 | element 1 |
| 2 | 17.89 | 0.5 | air |  |
| 3 | 17.06 | 4 | 1.63854 / 55.4 | element 2 |
| 4 | 98.66 | d4 | air |  |
| 5 | infinity | 2.1 | air | stop |
| 6 | -17.48 | 1.5 | 1.717 / 47.9 | element 3 |
| 7 | 8.8 | 7.86 | 1.64769 / 33.8 | element 4 |
| 8 | -23.57 | 0.2 | air |  |
| 9 | 31.87 | 1.2 | 1.84666 / 23.9 | element 5 |
| 10 | 13.28 | 5.4 | 1.58313 / 59.4 | element 6 |
| 11 | -22.13 | d11 | air | asphere |
| 12 | -31.89 | 2.8 | 1.84666 / 23.8 | element 7 |
| 13 | -21.36 | 0.2 | air |  |
| 14 | -27.64 | 1.5 | 1.72 / 50.3 | element 8 |
| 15 | 2438.66 | 5.12 | air |  |
| 16 | -20.66 | 1.8 | 1.58913 / 61.2 | element 9 |
| 17 | -132.61 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.4 | -1.75E-05 | -5.74E-08 | -2.55E-09 | -6.06E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.14 | mm | 0.157 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 64.62 | mm | 0.258 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 105.77 | mm | 0.423 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
