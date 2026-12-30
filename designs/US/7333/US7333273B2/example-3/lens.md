# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9

- lens: US7333273B2/example-3
- source: US7333273B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6 to 5.9
- half_field_deg: 39.09 to 14.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 12 elements and one aspheric surface. The focal length is 18.5 to 53.4
mm at f/3.6 to 5.9, with a half field of 39.09 to 14.93 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 39.09 | 34.4246 | 1.8235 | 9.2265 | 38.49996 |
| 2 | 35 | not given | not given | 9.4609 | 6.0609 | 4.9953 | 51.50874 |
| 3 | 53.4 | 5.9 | 14.93 | 1.1 | 9.2463 | 1.7982 | 66.49996 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.7025 | 1 | 1.6727 / 32.11 | element 1 |
| 2 | 20.1309 | 0.15 | 1.55389 / 38.09 | element 2 |
| 3 | 18.0307 | 7.882 | air | asphere |
| 4 | -67.9454 | 1 | 1.51633 / 64.14 | element 3 |
| 5 | 33.0065 | 5.1397 | air |  |
| 6 | 49.5584 | 3.2468 | 1.84666 / 23.78 | element 4 |
| 7 | 256.707 | d7 | air |  |
| 8 | 111.0735 | 2.5188 | 1.58144 / 40.75 | element 5 |
| 9 | -40.898 | 0.1 | air |  |
| 10 | 19.5663 | 3.6188 | 1.51633 / 64.14 | element 6 |
| 11 | -42.8673 | 1 | 1.80518 / 25.43 | element 7 |
| 12 | 144.3448 | d12 | air |  |
| 13 | infinity | 3.061 | air | stop |
| 14 | -43.931 | 3 | 1.80518 / 25.43 | element 8 |
| 15 | -13.9063 | 1 | 1.7725 / 49.61 | element 9 |
| 16 | 41.4061 | d16 | air |  |
| 17 | -124.996 | 2.6553 | 1.51633 / 64.14 | element 10 |
| 18 | -18.7086 | 0.1 | air |  |
| 19 | 67.1213 | 4.5017 | 1.51633 / 64.14 | element 11 |
| 20 | -15.4403 | 1 | 1.80518 / 25.43 | element 12 |
| 21 | -46.9391 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 6.4786E-06 | 7.0007E-09 | -5.0998E-11 | 8.3527E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent has a flare stopper D21 = 0, 13.0089 and 28 mm behind the last lens surface and prints
  the distance from there to the image, 38.5 mm. The last thickness d21 is the sum.
- The equation of the patent has 1 - kappa y^2/r^2 under the root, which would make kappa = 1 + K.
  Real rays focus only if the printed kappa is K itself, in all seven examples, so it is taken as K.
