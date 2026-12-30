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
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d19 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.45 | not given | not given | 0.6 | 15.064 | 10.584 | 5.72 | 4.602 | 0.618669 |
| 2 | 16.7 | not given | not given | 7.649 | 8.015 | 4.142 | 8.03 | 8.734 | 0.601513 |
| 3 | 42.85 | not given | not given | 13.664 | 2 | 0.7 | 9.674 | 10.532 | 0.609856 |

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
| 14 | 15.772 | 1.46 | 1.58913 / 61.2 | element 7, asphere |
| 15 | -295.041 | d15 | air |  |
| 16 | 8.936 | 2.04 | 1.48749 / 70.2 | element 8 |
| 17 | 21.411 | 2.94 | 1.7552 / 27.5 | element 9 |
| 18 | 7.06 | 3.53 | 1.48749 / 70.2 | element 10 |
| 19 | -28.046 | d19 | air | asphere |
| 20 | 11.805 | 1.85 | 1.607 / 27 | element 11, asphere |
| 21 | 6.225 | d21 | air | asphere |
| 22 | 8.884 | 1.69 | 1.53175 / 56.66 | element 12, asphere |
| 23 | 26.536 | 0.2 | air | asphere |
| 24 | infinity | 1.48 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.4 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -6.0073E-05 | -1.4332E-08 | 8.5157E-09 | -1.4004E-10 | 0 |
| 19 | 0 | 3.5166E-04 | 3.4738E-06 | -1.014E-07 | 4.3485E-09 | 0 |
| 20 | 0 | -6.9354E-04 | 2.0358E-05 | -1.7727E-06 | 6.036E-08 | 0 |
| 21 | 0 | -1.2663E-03 | 3.6253E-05 | -3.1072E-06 | 1.1679E-07 | 0 |
| 22 | 0 | -9.1694E-04 | 1.9851E-05 | -6.3239E-06 | 4.1531E-07 | -5.3338E-09 |
| 23 | 0 | -1.2887E-03 | -2.3379E-05 | -2.0835E-06 | 2.765E-07 | -1.9095E-09 |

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
