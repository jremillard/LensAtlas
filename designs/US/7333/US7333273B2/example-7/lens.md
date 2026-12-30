# Zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.6 to 5.76

- lens: US7333273B2/example-7
- source: US7333273B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 53.4
- f_number: 3.6 to 5.76
- half_field_deg: 39.09 to 14.93
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, imaging apparatus and method for
varying focal length". It has 12 elements and 2 aspheric surfaces. The focal length is 18.5 to 53.4
mm at f/3.6 to 5.76, with a half field of 39.09 to 14.93 degrees. The table gives 3 positions.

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
| 1 | 18.5 | 3.6 | 39.09 | 33.501 | 1.104 | 8.88 | 38.499 |
| 2 | 35 | not given | not given | 9.235 | 4.583 | 5.407 | 53.135 |
| 3 | 53.4 | 5.76 | 14.93 | 1.1 | 7.955 | 2.02 | 68.502 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.3636 | 1 | 1.58913 / 61.18 | element 1 |
| 2 | 18.0047 | 0.1 | 1.55389 / 38.09 | element 2 |
| 3 | 16.2706 | 9.6651 | air | asphere |
| 4 | -111.9321 | 1 | 1.58913 / 61.18 | element 3 |
| 5 | 30.9798 | 4.0188 | air |  |
| 6 | 37.2483 | 3.198 | 1.84666 / 23.78 | element 4 |
| 7 | 82.4283 | d7 | air |  |
| 8 | 29.2959 | 2.8333 | 1.581439 / 40.75 | element 5 |
| 9 | -45.4968 | 1.2436 | air |  |
| 10 | 26.9363 | 3.5 | 1.51633 / 64.14 | element 6 |
| 11 | -30.2204 | 1 | 1.84666 / 23.78 | element 7 |
| 12 | 170.5988 | d12 | air |  |
| 13 | infinity | 1.8561 | air | stop |
| 14 | -35.3429 | 2 | 1.784718 / 25.71 | element 8 |
| 15 | -13.6521 | 1 | 1.72342 / 37.95 | element 9 |
| 16 | 54.7652 | d16 | air |  |
| 17 | -63.7885 | 0.5 | 1.58518 / 30.24 | element 10 |
| 18 | 74.9879 | 0.1 | air | asphere |
| 19 | 80.0562 | 3.2643 | 1.51633 / 64.15 | element 11 |
| 20 | -23.3244 | 0.1 | air |  |
| 21 | 225.0632 | 2.3577 | 1.51633 / 64.15 | element 12 |
| 22 | -43.0774 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | 1.7937E-05 | 1.9985E-08 | 7.7638E-12 | 1.32429E-13 |
| 18 | 0 | 1.32435E-05 | 1.03858E-07 | -1.69082E-09 | 8.76925E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent has a flare stopper D22 = 0, 14.637 and 30 mm behind the last lens surface and prints
  the distance from there to the image, 38.499 mm. The last thickness d22 is the sum.
- The equation of the patent has 1 - kappa y^2/r^2 under the root, which would make kappa = 1 + K.
  Real rays focus only if the printed kappa is K itself, in all seven examples, so it is taken as K.
