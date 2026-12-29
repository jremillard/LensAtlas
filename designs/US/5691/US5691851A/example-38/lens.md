# Zoom lens, 5 elements, 24.5 to 58.02 mm, f/4.2 to 7.5

- lens: US5691851A/example-38
- source: US5691851A
- example: Example 38, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.5 to 58.02
- f_number: 4.2 to 7.5
- half_field_deg: 41.45 to 20.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 5 elements and 3 aspheric
surfaces. The focal length is 24.5 to 58.02 mm at f/4.2 to 7.5, with a half field of 41.45 to 20.45
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d4 | d7 | d9 | d11 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24.5 | 4.2 | 41.45 | 8.61 | 1.44 | 0.8 | 13.33 | 7.413419 |
| 2 | 37.7 | not given | not given | 13.49 | 4.47 | 3.5 | 0.63 | 34.188268 |
| 3 | 58.02 | 7.5 | 20.45 | 0.8 | 5.24 | 5.98 | 1.24 | 45.849384 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -131.38 | 1.1 | 1.48749 / 70.2 | element 1 |
| 2 | 23.63 | d2 | air |  |
| 3 | 12.94 | 2 | 1.6516 / 58.5 | element 2 |
| 4 | 211.88 | d4 | air |  |
| 5 | infinity | 4.16 | air | stop |
| 6 | -18.95 | 1.3 | 1.80518 / 25.4 | element 3, asphere |
| 7 | 324.51 | d7 | air |  |
| 8 | 198.78 | 5.6 | 1.7725 / 49.6 | element 4 |
| 9 | -13.46 | d9 | air | asphere |
| 10 | -16.9 | 1.4 | 1.60729 / 49.2 | element 5, asphere |
| 11 | -116.03 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 6.135 | -3.311E-05 | -9.547E-07 | -6.93E-09 |
| 9 | -2.592 | -1.308E-04 | 3.294E-07 | -1.223E-09 |
| 10 | 0.2602 | -9.223E-06 | 2.078E-07 | -5.088E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.5 | mm | 0.098 | printed | lens table of Example 38 in text.md |
| f_2 | focal length | position 2 | 37.7 | mm | 0.151 | printed | lens table of Example 38 in text.md |
| f_3 | focal length | position 3 | 58.02 | mm | 0.232 | printed | lens table of Example 38 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The number of this example is missing in the heading. It stands between examples 37 and 39.
