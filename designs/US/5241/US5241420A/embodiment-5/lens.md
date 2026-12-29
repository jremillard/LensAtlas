# Zoom lens, 16 elements, 36.16 to 131.5 mm, f/4.6 to 5.8

- lens: US5241420A/embodiment-5
- source: US5241420A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.16 to 131.5
- f_number: 4.6 to 5.8
- half_field_deg: 30.9 to 9.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 16 elements and
one aspheric surface. The focal length is 36.16 to 131.5 mm at f/4.6 to 5.8, with a half field of
30.9 to 9.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.16 | 4.6 | 30.9 | 0.95 | 16.922 | 7.5 | 3.88 | 43.804051 |
| 2 | 68.96 | not given | not given | 13.844 | 8.551 | 3.791 | 15.8 | 43.805064 |
| 3 | 131.5 | 5.8 | 9.3 | 23.55 | 0.74 | 1.612 | 29.78 | 43.806318 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.383 | 1.94 | 1.80518 / 25.43 | element 1 |
| 2 | 49.0551 | 5.6 | 1.62041 / 60.27 | element 2 |
| 3 | -671.5974 | 0.15 | air |  |
| 4 | 31.1004 | 4 | 1.497 / 81.61 | element 3 |
| 5 | 67.9099 | d5 | air |  |
| 6 | 56.0097 | 1.05 | 1.81554 / 44.36 | element 4 |
| 7 | 14.9031 | 4.35 | air |  |
| 8 | -78.0215 | 0.85 | 1.795 / 45.29 | element 5 |
| 9 | 47.3279 | 0.1 | air |  |
| 10 | 26.053 | 3.5 | 1.84666 / 23.78 | element 6 |
| 11 | -30.2545 | 0.81 | 1.7725 / 49.66 | element 7 |
| 12 | -758.2806 | 0.9561 | air |  |
| 13 | -28.0121 | 0.85 | 1.8503 / 32.18 | element 8 |
| 14 | -146.5327 | d14 | air |  |
| 15 | infinity | 1.1 | air | stop |
| 16 | 46.8087 | 2.38 | 1.603 / 65.48 | element 9 |
| 17 | -44.7515 | 0.15 | air |  |
| 18 | 31.9221 | 2.48 | 1.50378 / 66.81 | element 10 |
| 19 | -481.5668 | 0.545 | air |  |
| 20 | -36.9379 | 1.21 | 1.80518 / 25.43 | element 11 |
| 21 | -4984.2983 | d21 | air |  |
| 22 | 99.6608 | 2.46 | 1.74 / 28.29 | element 12 |
| 23 | -67.4904 | 1 | air |  |
| 24 | 34.7772 | 2 | 1.80518 / 25.43 | element 13 |
| 25 | 18.7778 | 2.3532 | air |  |
| 26 | 159.326 | 2.32 | 1.497 / 81.61 | element 14 |
| 27 | -50.0169 | 0.5 | air |  |
| 28 | 17.9495 | 2.64 | 1.48749 / 70.2 | element 15 |
| 29 | 19.7258 | d29 | air |  |
| 30 | 54.4622 | 2.2 | 1.49216 / 57.5 | element 16 |
| 31 | 42.3593 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 31 | 0 | 3.2055E-06 | -2.4374E-08 | 1.0186E-10 | -1.4394E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.16 | mm | 0.145 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 68.96 | mm | 0.276 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 131.5 | mm | 0.526 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
