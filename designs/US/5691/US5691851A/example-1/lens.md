# Zoom lens, 14 elements, 28.84 to 101.48 mm, f/3.6 to 8.2

- lens: US5691851A/example-1
- source: US5691851A
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 101.48
- f_number: 3.6 to 8.2
- half_field_deg: 36.9 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 14 elements and one
aspheric surface. The focal length is 28.84 to 101.48 mm at f/3.6 to 8.2, with a half field of 36.9
to 12.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d8 | d10 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 3.6 | 36.9 | 8.23 | 0.8 | 2.6 | 12.21 | 5.235879 |
| 2 | 53.76 | not given | not given | 4.52 | 4.51 | 11.64 | 5.69 | 21.836252 |
| 3 | 101.48 | 8.2 | 12.05 | 0.96 | 8.07 | 21.21 | 0.79 | 48.584037 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -107.63 | 1.3 | 1.804 / 46.6 | element 1 |
| 2 | 29.11 | 3.5 | 1.80518 / 25.4 | element 2 |
| 3 | 188.37 | 0.38 | air |  |
| 4 | 248.08 | 1.1 | 1.60342 / 38 | element 3 |
| 5 | 33.55 | d5 | air |  |
| 6 | 33.4 | 1 | 1.84666 / 23.8 | element 4 |
| 7 | 19.67 | 2.7 | 1.48749 / 70.2 | element 5 |
| 8 | -176.19 | d8 | air |  |
| 9 | 29.75 | 2.8 | 1.56873 / 63.2 | element 6 |
| 10 | -53.64 | d10 | air |  |
| 11 | -19.54 | 0.87 | 1.64769 / 33.8 | element 7 |
| 12 | -93.56 | 1 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | -57.06 | 0.78 | 1.48749 / 70.2 | element 8 |
| 15 | 36.54 | 2.1 | 1.84666 / 23.8 | element 9 |
| 16 | -45.52 | 4.85 | air |  |
| 17 | 34.65 | 1.1 | 1.84666 / 23.8 | element 10 |
| 18 | 12.82 | 5.5 | 1.58313 / 59.4 | element 11 |
| 19 | -23.25 | d19 | air | asphere |
| 20 | -33.52 | 3 | 1.84666 / 23.8 | element 12 |
| 21 | -17.94 | 0.15 | air |  |
| 22 | -20.79 | 1.3 | 1.83481 / 42.7 | element 13 |
| 23 | -171.17 | 4.39 | air |  |
| 24 | -17.91 | 1.5 | 1.7859 / 44.2 | element 14 |
| 25 | -73.32 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 19 | -0.337 | 1.15E-05 | -2.6E-08 | -2.6E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 53.76 | mm | 0.215 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 101.48 | mm | 0.406 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the Abbe number of surface 24 is 44.2, not 14. The text prints "N14 =
  1.78590  14 = 44.2"; the letter nu is lost there, and 14 is its number.
