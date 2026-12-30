# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.68

- lens: US7333273B2/example-8
- source: US7333273B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6 to 5.68
- half_field_deg: 39.09 to 14.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 12 elements and 2 aspheric surfaces. The focal length is 18.5 to 53.4
mm at f/3.6 to 5.68, with a half field of 39.09 to 14.93 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d7 | d12 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.6 | 39.09 | 34.105 | 1.04 | 12.211 | 38.5 |
| 2 | 35 | not given | not given | 9.173 | 6.236 | 7.009 | 52.275 |
| 3 | 53.4 | 5.68 | 14.93 | 1.1 | 11.08 | 2.173 | 66.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.329 | 1 | 1.58913 / 61.18 | element 1 |
| 2 | 19.6848 | 0.1 | 1.55389 / 38.09 | element 2 |
| 3 | 17.4453 | 8.8628 | air | asphere |
| 4 | -74.525 | 1 | 1.51633 / 64.14 | element 3 |
| 5 | 29.1392 | 4.056 | air |  |
| 6 | 41.846 | 2.7483 | 1.80518 / 25.43 | element 4 |
| 7 | 140.031 | d7 | air |  |
| 8 | 42.0101 | 2.7332 | 1.48749 / 70.24 | element 5 |
| 9 | -42.2685 | 4.7621 | air |  |
| 10 | 24.2832 | 3.5 | 1.51633 / 64.14 | element 6 |
| 11 | -46.842 | 1 | 1.84666 / 23.78 | element 7 |
| 12 | 462.4247 | d12 | air |  |
| 13 | infinity | 1.8772 | air | stop |
| 14 | -40.19 | 2 | 1.84666 / 23.78 | element 8 |
| 15 | -21.1336 | 1 | 1.7725 / 49.61 | element 9 |
| 16 | 70.4504 | d16 | air |  |
| 17 | -40 | 0.9463 | 1.58518 / 30.24 | element 10 |
| 18 | -35.1163 | 0.1 | air | asphere |
| 19 | 76.8171 | 4.0986 | 1.58913 / 61.18 | element 11 |
| 20 | -18.7592 | 0.1 | air |  |
| 21 | -54.0847 | 1 | 1.84666 / 23.78 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.05417E-05 | 1.23041E-08 | -9.58113E-12 | 3.55941E-14 |
| 18 | 0 | 3.75962E-05 | 1.51983E-07 | -4.00722E-10 | 3.69316E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent has a flare stopper D22 = 0, 13.775 and 28 mm behind the last lens surface and prints
  the distance from there to the image, 38.5 mm. The last thickness d22 is the sum.
- The equation of the patent has 1 - kappa y^2/r^2 under the root, which would make kappa = 1 + K.
  Real rays focus only if the printed kappa is K itself, in all seven examples, so it is taken as K.
