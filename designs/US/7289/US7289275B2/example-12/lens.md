# Zoom lens, 7 elements, 4.29 to 25.3 mm, f/2.5 to 6.9

- lens: US7289275B2/example-12
- source: US7289275B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.29 to 25.3
- f_number: 2.5 to 6.9
- half_field_deg: 35.1 to 6.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the system". It has 7 elements and 3 aspheric surfaces. The focal length is 4.29 to 25.3 mm
at f/2.5 to 6.9, with a half field of 35.1 to 6.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.29 | 2.5 | 35.1 | 22.31 | 3.54 | 4.16 | 0.501508 |
| 2 | 14.31 | not given | not given | 4.94 | 16.87 | 3.5 | 0.507083 |
| 3 | 25.3 | 6.9 | 6.8 | 1.78 | 30.62 | 2.42 | 0.513657 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.847 | 1.8 | 1.882997 / 40.8 | element 1, asphere |
| 2 | 5.319 | 2.49 | air | asphere |
| 3 | 9.526 | 1.75 | 1.92286 / 18.9 | element 2 |
| 4 | 16.478 | d4 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 10.394 | 1.45 | 1.639999 / 60.1 | element 3 |
| 7 | 62.083 | 0.1 | air |  |
| 8 | 6.334 | 2.1 | 1.772499 / 49.6 | element 4, asphere |
| 9 | -51.827 | 1.55 | 2.0033 / 28.3 | element 5 |
| 10 | 5.096 | 0.55 | air |  |
| 11 | 22.577 | 1.2 | 1.834 / 37.2 | element 6 |
| 12 | -21.511 | d12 | air |  |
| 13 | 12.44 | 1.6 | 1.51633 / 64.1 | element 7 |
| 14 | 110.419 | d14 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 16.6792 | 3.2989E-05 | -3.75031E-06 | 7.54949E-08 | -8.64945E-10 |
| 2 | -1.28756 | 6.3845E-04 | 5.28748E-06 | -1.0726E-07 | 7.71211E-10 |
| 8 | -3.0031 | 1.38557E-03 | -1.77869E-05 | 5.11304E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.29 | mm | 0.0172 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 14.31 | mm | 0.0572 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 25.3 | mm | 0.101 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
