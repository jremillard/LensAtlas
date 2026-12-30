# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.9

- lens: US7333273B2/example-4
- source: US7333273B2
- example: Example 4, in text.md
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
| 1 | 18.5 | 3.6 | 39.09 | 32.3039 | 1.9177 | 9.463 | 38.49944 |
| 2 | 35 | not given | not given | 8.9287 | 6.5244 | 4.8668 | 51.32407 |
| 3 | 53.4 | 5.9 | 14.93 | 1.1 | 9.7501 | 1.6219 | 66.49945 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.7286 | 1 | 1.51742 / 52.42 | element 1 |
| 2 | 19.5918 | 0.15 | 1.55389 / 38.09 | element 2 |
| 3 | 17.4913 | 7.4525 | air | asphere |
| 4 | -132.5935 | 1 | 1.51823 / 58.96 | element 3 |
| 5 | 29.4829 | 5.7549 | air |  |
| 6 | 41.3914 | 2.5 | 1.76182 / 26.52 | element 4 |
| 7 | 106.6932 | d7 | air |  |
| 8 | 75.4871 | 2.5 | 1.51742 / 52.42 | element 5 |
| 9 | -40.2097 | 0.1 | air |  |
| 10 | 19.4944 | 3.5 | 1.51823 / 58.96 | element 6 |
| 11 | -35.2115 | 1 | 1.74077 / 27.79 | element 7 |
| 12 | 110.7457 | d12 | air |  |
| 13 | infinity | 2.4103 | air | stop |
| 14 | -44.074 | 3 | 1.80518 / 25.43 | element 8 |
| 15 | -14.3817 | 1 | 1.7725 / 49.61 | element 9 |
| 16 | 42.8437 | d16 | air |  |
| 17 | -142.553 | 2.7062 | 1.51742 / 52.42 | element 10 |
| 18 | -18.5433 | 0.1 | air |  |
| 19 | 58.6387 | 4.5744 | 1.51823 / 58.96 | element 11 |
| 20 | -15.5034 | 1 | 1.80518 / 25.43 | element 12 |
| 21 | -51.5403 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 8.2214E-06 | 3.3536E-09 | -2.5614E-11 | 4.9192E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent has a flare stopper D21 = 0, 12.825 and 28 mm behind the last lens surface and prints
  the distance from there to the image, 38.4994 mm. The last thickness d21 is the sum.
- The equation of the patent has 1 - kappa y^2/r^2 under the root, which would make kappa = 1 + K.
  Real rays focus only if the printed kappa is K itself, in all seven examples, so it is taken as K.
