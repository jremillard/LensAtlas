# Zoom lens, 17 elements, 36.2 to 131 mm, f/4.6 to 5.8

- lens: US5416639A/embodiment-8
- source: US5416639A
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 131
- f_number: 4.6 to 5.8
- half_field_deg: 30.15 to 17.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 17 elements and
3 aspheric surfaces. The focal length is 36.2 to 131 mm at f/4.6 to 5.8, with a half field of 30.15
to 17.56 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 | d23 | d29 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.6 | 30.15 | 39.258 | 4.907 | 10.682 | 0.65 | 38.083518 |
| 2 | 66.2 | not given | not given | 17.095 | 7.939 | 6.011 | 24.457 | 38.08505 |
| 3 | 131 | 5.8 | 17.56 | 0.65 | 23.965 | 0.5 | 30.395 | 38.072455 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -223.0764 | 1.85 | 1.76182 / 26.55 | element 1, asphere |
| 2 | -93.5144 | 0.12 | air |  |
| 3 | -116.7127 | 0.85 | 1.81554 / 44.36 | element 2 |
| 4 | 28.7056 | 0.12 | air |  |
| 5 | 27.6554 | 4.85 | 1.84666 / 23.88 | element 3 |
| 6 | 75.2765 | 0.834 | air |  |
| 7 | 94.268 | 2 | 1.48749 / 70.2 | element 4 |
| 8 | -325.4895 | 0.8 | 1.6968 / 55.52 | element 5 |
| 9 | 37.8726 | d9 | air |  |
| 10 | 38.7791 | 1 | 1.85026 / 32.28 | element 6, asphere |
| 11 | 19.8769 | 6.2 | 1.6968 / 55.52 | element 7 |
| 12 | -74.0633 | 0.55 | 1.84666 / 23.88 | element 8 |
| 13 | -358.8865 | 0.12 | air |  |
| 14 | 37.0599 | 3.5 | 1.497 / 81.61 | element 9 |
| 15 | -226.1367 | 0.12 | air |  |
| 16 | 35.5491 | 3 | 1.497 / 81.61 | element 10 |
| 17 | 153.643 | d17 | air | asphere |
| 18 | infinity | 2 | air | stop |
| 19 | 341.9337 | 1.91 | 1.53358 / 51.56 | element 11 |
| 20 | 20.0111 | 3.7582 | air |  |
| 21 | -20.8036 | 0.65 | 1.51821 / 65.04 | element 12 |
| 22 | 21.9088 | 2.15 | 1.72825 / 28.46 | element 13 |
| 23 | -298.0561 | d23 | air |  |
| 24 | -167.0599 | 2.5 | 1.53113 / 62.44 | element 14 |
| 25 | -35.3445 | 0.1 | air |  |
| 26 | -435.8022 | 5.85 | 1.48749 / 70.2 | element 15 |
| 27 | -14.4781 | 0.12 | air |  |
| 28 | -14.4036 | 0.85 | 1.834 / 37.16 | element 16 |
| 29 | -28.0912 | d29 | air |  |
| 30 | -250.4406 | 2.2 | 1.57135 / 52.92 | element 17 |
| 31 | -132.5105 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.0108E-07 | -1.726E-09 | 2.2527E-12 | -1.9554E-15 |
| 10 | 0 | 8.0578E-07 | 3.8063E-09 | -1.2553E-11 | 2.6607E-14 |
| 17 | 0 | 1.8796E-06 | 1.6898E-09 | -3.0787E-11 | 9.7607E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 66.2 | mm | 0.265 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints 35.12 degrees at the short end; this does not fit the other examples.
