# Zoom lens, 12 elements, 19 to 54 mm, f/3.65 to 5.88

- lens: US10437026B2/example-11
- source: US10437026B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19 to 54
- f_number: 3.65 to 5.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, and method
for zooming the zoom lens system". It has 12 elements and 3 aspheric surfaces. The focal length is
19 to 54 mm at f/3.65 to 5.88. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 19 | 3.65 | not given | 28.74 | 3.64 | 12.59 | 39.366149 |
| 2 | not given | not given | not given | 9.04 | 9.5 | 6.73 | 51.652141 |
| 3 | 54 | 5.88 | not given | 1.72 | 15.34 | 0.89 | 68.445932 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110 | 1.7 | 1.5168 / 64.12 | element 1 |
| 2 | 17.2 | 0.1 | 1.5539 / 38.09 | element 2 |
| 3 | 14.913 | 9.5 | air | asphere |
| 4 | -97.315 | 1 | 1.5168 / 64.12 | element 3 |
| 5 | 36.219 | 1 | air |  |
| 6 | 33.516 | 2.9 | 1.7552 / 27.51 | element 4 |
| 7 | 114.806 | d7 | air |  |
| 8 | 35.379 | 3 | 1.5168 / 64.12 | element 5 |
| 9 | -40.809 | 0.1 | air |  |
| 10 | 25.811 | 3.5 | 1.5168 / 64.12 | element 6 |
| 11 | -29.8 | 1 | 1.7495 / 35.04 | element 7 |
| 12 | 82.862 | d12 | air |  |
| 13 | infinity | 1.78 | air | stop |
| 14 | -46.332 | 2 | 1.8503 / 32.35 | element 8 |
| 15 | -14.027 | 1 | 1.804 / 46.58 | element 9 |
| 16 | 62.28 | d16 | air | asphere |
| 17 | 69.419 | 0.07 | 1.5539 / 38.09 | element 10, asphere |
| 18 | 69.419 | 5.5 | 1.603 / 65.47 | element 11 |
| 19 | -14.809 | 1.5 | 1.8052 / 25.43 | element 12 |
| 20 | -22.287 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.6377E-05 | 2.4342E-08 | -1.5364E-11 | 2.1684E-13 |
| 16 | 16.882 | -1.1191E-05 | 0 | 0 | 0 |
| 17 | 31.566 | -3.2797E-05 | -6.0249E-08 | 9.8569E-10 | -1.018E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19 | mm | 0.076 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 54 | mm | 0.216 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 3: the patent prints κ = 0 in a formula with the root of 1 - κ h²/r², where a sphere has κ
  = 1. That is a parabola, K = -1. This file had K = 0 before. With K = -1 the blur on the axis is
  about 38 times smaller, and over the field about 25 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
