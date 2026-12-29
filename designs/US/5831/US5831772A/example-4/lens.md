# Zoom lens, 9 elements, 39.06 to 104.84 mm, f/3.9 to 8.2

- lens: US5831772A/example-4
- source: US5831772A
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.06 to 104.84
- f_number: 3.9 to 8.2
- half_field_deg: 29 to 11.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 9 elements and one
aspheric surface. The focal length is 39.06 to 104.84 mm at f/3.9 to 8.2, with a half field of 29 to
11.65 degrees. The table gives 3 positions.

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
| 1 | 39.06 | 3.9 | 29 | 1.2 | 14.66 | 6.090976 |
| 2 | 64.01 | not given | not given | 9.36 | 6.83 | 23.544056 |
| 3 | 104.84 | 8.2 | 11.65 | 15.38 | 1.14 | 51.000018 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.02 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 25.51 | 1 | air |  |
| 3 | 20.46 | 2.5 | 1.48749 / 70.2 | element 2 |
| 4 | 265.87 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -16.1 | 1.2 | 1.48749 / 70.2 | element 3 |
| 7 | -1040.16 | 6.32 | 1.80518 / 25.4 | element 4 |
| 8 | -34.42 | 3.39 | air |  |
| 9 | 36.62 | 1.1 | 1.84666 / 23.9 | element 5 |
| 10 | 15.45 | 4.8 | 1.58313 / 59.4 | element 6 |
| 11 | -25.96 | d11 | air | asphere |
| 12 | -27.16 | 2.6 | 1.84666 / 23.8 | element 7 |
| 13 | -19.14 | 0.15 | air |  |
| 14 | -30.97 | 1.4 | 1.713 / 53.8 | element 8 |
| 15 | -167.29 | 4.67 | air |  |
| 16 | -18.94 | 1.7 | 1.7432 / 49.3 | element 9 |
| 17 | -95.35 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.122 | 9.94E-06 | -8E-09 | 7.15E-10 | -1.31E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.06 | mm | 0.156 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 64.01 | mm | 0.256 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 104.84 | mm | 0.419 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
