# Zoom lens, 12 elements, 18.7 to 53.4 mm, f/3.6 to 5.8

- lens: US10437026B2/example-8
- source: US10437026B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.7 to 53.4
- f_number: 3.6 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus, and method
for zooming the zoom lens system". It has 12 elements and one aspheric surface. The focal length is
18.7 to 53.4 mm at f/3.6 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.7 | 3.6 | not given | 31.87 | 2.6 | 11.09 | 37.589559 |
| 2 | 35.1 | 4.8 | not given | 9.65 | 7.96 | 5.73 | 53.089409 |
| 3 | 53.4 | 5.8 | not given | 2.18 | 12.19 | 1.5 | 70.684002 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.035 | 1.9 | 1.5168 / 64.1 | element 1 |
| 2 | 15 | 0.2 | 1.5539 / 38.09 | element 2 |
| 3 | 12.8 | 10.4 | air | asphere |
| 4 | -437.199 | 1.7 | 1.5891 / 61.16 | element 3 |
| 5 | 32.272 | 0.4 | air |  |
| 6 | 24.794 | 3.4 | 1.7552 / 27.51 | element 4 |
| 7 | 57.814 | d7 | air |  |
| 8 | 25.9 | 1.2 | 1.8467 / 23.78 | element 5 |
| 9 | 15.477 | 4.6 | 1.54 / 59.45 | element 6 |
| 10 | -38.388 | 0.1 | air |  |
| 11 | 27.92 | 2.3 | 1.5174 / 52.31 | element 7 |
| 12 | 62.795 | d12 | air |  |
| 13 | infinity | 2.9 | air | stop |
| 14 | -35.9 | 2.8 | 1.8503 / 32.35 | element 8 |
| 15 | -10.5 | 0.9 | 1.816 / 46.62 | element 9 |
| 16 | 100.889 | 4.6 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | -300 | 3 | 1.4875 / 70.41 | element 10 |
| 19 | -23.887 | 0.1 | air |  |
| 20 | 98.237 | 5.3 | 1.4875 / 70.41 | element 11 |
| 21 | -17.144 | 1.4 | 1.8503 / 32.35 | element 12 |
| 22 | -39.167 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 3.1326E-05 | 7.0791E-08 | -7.5481E-11 | 1.2273E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.7 | mm | 0.0748 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 35.1 | mm | 0.193 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.545 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 3: the patent prints κ = 0 in a formula with the root of 1 - κ h²/r², where a sphere has κ
  = 1. That is a parabola, K = -1. This file had K = 0 before. With K = -1 the blur on the axis is
  about 4 times smaller, and over the field about 8 times.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Conic of surface 3: the table prints 1 for the conical coefficient, which would be a sphere (K =
  0) in the equation of the patent. With it the lens is far from sharp at the long focal lengths.
  With K = -1 all positions are sharp. Example 11, whose surface 3 is alike, prints 0, which is K =
  -1.
- The spaces after surface 7, 12, 17 of the patent change from position to position. The printed
  values of D17, 15.69, 10.33 and 6.1, are counted from surface 16: this file has 4.6 less, because
  the fixed stop, surface 17, stands 4.6 behind surface 16. Only then do the focal lengths come near
  the printed ones (18.72, 34.95 and 52.96 mm). The trace gives a back focus of 37.59, 53.09 and
  70.68 mm, the patent prints 38.36, 54.08 and 72.07.
