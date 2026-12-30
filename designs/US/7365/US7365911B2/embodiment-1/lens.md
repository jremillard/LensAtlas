# Zoom lens, 12 elements, 6.45 to 42.85 mm

- lens: US7365911B2/embodiment-1
- source: US7365911B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.45 to 42.85
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 12 elements and 6 aspheric surfaces. The focal length is 6.45 to 42.85 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d20 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.45 | not given | not given | 0.6 | 14.464 | 10.584 | 5.72 | 4.602 | 0.618669 |
| 2 | 16.7 | not given | not given | 7.649 | 7.415 | 4.142 | 8.03 | 8.734 | 0.601513 |
| 3 | 42.85 | not given | not given | 13.664 | 1.4 | 0.7 | 9.674 | 10.532 | 0.609856 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.004 | 0.6 | 1.84666 / 23.8 | element 1 |
| 2 | 18.104 | 1.97 | air |  |
| 3 | infinity | 12.13 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 65.254 | 1.71 | 1.48749 / 70.2 | element 2 |
| 6 | -29.601 | 0.2 | air |  |
| 7 | 21.916 | 1.79 | 1.72916 / 54.7 | element 3 |
| 8 | -105.352 | d8 | air |  |
| 9 | -177.704 | 0.55 | 1.883 / 40.8 | element 4 |
| 10 | 9.761 | 1.26 | air |  |
| 11 | -12.449 | 0.5 | 1.7725 / 49.6 | element 5 |
| 12 | 11.287 | 1.32 | 1.92286 / 20.9 | element 6 |
| 13 | -112.344 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 15.772 | 1.46 | 1.58913 / 61.2 | element 7, asphere |
| 16 | -295.041 | d16 | air |  |
| 17 | 8.936 | 2.04 | 1.48749 / 70.2 | element 8 |
| 18 | 21.411 | 2.94 | 1.7552 / 27.5 | element 9 |
| 19 | 7.06 | 3.53 | 1.48749 / 70.2 | element 10 |
| 20 | -28.046 | d20 | air | asphere |
| 21 | 11.805 | 1.85 | 1.607 / 27 | element 11, asphere |
| 22 | 6.225 | d22 | air | asphere |
| 23 | 8.884 | 1.69 | 1.53175 / 56.66 | element 12, asphere |
| 24 | 26.536 | 0.2 | air | asphere |
| 25 | infinity | 1.48 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0 | -6.0073e-05 | -1.4332e-08 | 8.5157e-09 | -1.4004e-10 |  |
| 20 | 0 | 0.00035166 | 3.4738e-06 | -1.014e-07 | 4.3485e-09 |  |
| 21 | 0 | -0.00069354 | 2.0358e-05 | -1.7727e-06 | 6.036e-08 |  |
| 22 | 0 | -0.0012663 | 3.6253e-05 | -3.1072e-06 | 1.1679e-07 |  |
| 23 | 0 | -0.00091694 | 1.9851e-05 | -6.3239e-06 | 4.1531e-07 | -5.3338e-09 |
| 24 | 0 | -0.0012887 | -2.3379e-05 | -2.0835e-06 | 2.765e-07 | -1.9095e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 16.7 | mm | 0.0668 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 42.85 | mm | 0.171 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.6 in front of its surface 14. It is surface 14 here, so
  the later surfaces have a number that is higher by one than in the patent.
