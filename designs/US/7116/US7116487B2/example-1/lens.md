# Zoom lens, 14 elements, 14.871 to 74.184 mm

- lens: US7116487B2/example-1
- source: US7116487B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.871 to 74.184
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 14 elements and 4
aspheric surfaces. The focal length is 14.871 to 74.184 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.871 | not given | not given | 1 | 11.15 | 11.13 | 4.1 | 1 |
| 2 | 33.685 | not given | not given | 10.96 | 3.93 | 8.95 | 8.92 | 12.55 |
| 3 | 74.184 | not given | not given | 28.03 | 1 | 8.58 | 11.19 | 14.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.67 | 1.5 | 1.80518 / 25.42 | element 1 |
| 2 | 44.526 | 8.7 | 1.497 / 81.54 | element 2 |
| 3 | 3874659.084 | 0.2 | air |  |
| 4 | 38.299 | 5.5 | 1.62299 / 58.16 | element 3 |
| 5 | 149.092 | d5 | air |  |
| 6 | 47.513 | 1.2 | 1.7725 / 49.6 | element 4, asphere |
| 7 | 10.705 | 5.9 | air |  |
| 8 | -37.283 | 1.05 | 1.7725 / 49.6 | element 5 |
| 9 | 11.991 | 3.5 | 1.84666 / 23.78 | element 6 |
| 10 | -159.526 | 1.7 | air |  |
| 11 | -14.017 | 1.2 | 1.7725 / 49.6 | element 7 |
| 12 | -38.158 | d12 | air |  |
| 13 | infinity | 0.65 | air | stop |
| 14 | 17.453 | 3.5 | 1.497 / 81.54 | element 8 |
| 15 | -35.38 | 0.2 | air |  |
| 16 | 19.943 | 3.2 | 1.497 / 81.54 | element 9, asphere |
| 17 | -19.595 | 1 | 1.801 / 34.97 | element 10 |
| 18 | -170.727 | d18 | air |  |
| 19 | 15.606 | 5.5 | 1.497 / 81.54 | element 11 |
| 20 | -20.01 | 1 | 1.7725 / 49.6 | element 12 |
| 21 | -3292.381 | d21 | air | asphere |
| 22 | -11.529 | 1.5 | 1.54814 / 45.79 | element 13 |
| 23 | -35.763 | 5.58 | air |  |
| 24 | 31.596 | 3.5 | 1.6393 / 44.87 | element 14 |
| 25 | -1207.064 | d25 | air | asphere |
| 26 | infinity | 2.46 | 1.54771 / 62.84 |  |
| 27 | infinity | 1 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5 | air |  |
| 29 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.99 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.3444E-06 | -5.476E-08 | 4.46078E-10 | -1.3804E-12 |
| 16 | 0 | -3.25911E-05 | -2.24817E-09 | -1.97658E-09 | 9.986E-12 |
| 21 | 0 | 6.3532E-05 | -3.26695E-08 | 3.48949E-10 | 5.7363E-13 |
| 25 | 0 | -1.3379E-06 | -6.81344E-08 | 5.84722E-10 | -2.06452E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.871 | mm | 0.0595 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 33.685 | mm | 0.135 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 74.184 | mm | 0.297 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
