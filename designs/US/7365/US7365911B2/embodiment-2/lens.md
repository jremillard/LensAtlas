# Zoom lens, 12 elements, 6.45 to 42.85 mm

- lens: US7365911B2/embodiment-2
- source: US7365911B2
- example: Embodiment 2, in text.md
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
has 12 elements and 7 aspheric surfaces. The focal length is 6.45 to 42.85 mm. The table gives 3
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
| 1 | 6.45 | not given | not given | 0.589 | 15.834 | 9.813 | 3.861 | 5.164 | 0.635833 |
| 2 | 16.7 | not given | not given | 8.36 | 8.063 | 4.084 | 5.905 | 8.851 | 0.620519 |
| 3 | 42.85 | not given | not given | 15.023 | 1.4 | 0.7 | 8.513 | 9.627 | 0.607217 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.007 | 0.6 | 1.84666 / 23.8 | element 1 |
| 2 | 17.005 | 1.75 | air |  |
| 3 | infinity | 12.55 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 49.046 | 1.63 | 1.497 / 81.6 | element 2 |
| 6 | -41.063 | 0.2 | air |  |
| 7 | 28.035 | 1.75 | 1.7725 / 49.6 | element 3 |
| 8 | -61.414 | d8 | air |  |
| 9 | -51.589 | 0.55 | 1.834 / 37.2 | element 4 |
| 10 | 9.772 | 1.41 | air | asphere |
| 11 | -11.698 | 0.5 | 1.7725 / 49.6 | element 5 |
| 12 | 15.775 | 1.43 | 1.92286 / 20.9 | element 6 |
| 13 | -29.69 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 13.913 | 1.47 | 1.58913 / 61.2 | element 7, asphere |
| 16 | 58.613 | d16 | air |  |
| 17 | 7.916 | 2.26 | 1.497 / 81.6 | element 8 |
| 18 | 12.587 | 3.15 | 1.92286 / 20.9 | element 9 |
| 19 | 6.371 | 3.12 | 1.58313 / 59.4 | element 10 |
| 20 | 927.306 | d20 | air | asphere |
| 21 | 14.888 | 2.18 | 1.607 / 27 | element 11, asphere |
| 22 | 6.584 | d22 | air | asphere |
| 23 | 106.993 | 2.21 | 1.53175 / 56.66 | element 12, asphere |
| 24 | -11.545 | 0.2 | air | asphere |
| 25 | infinity | 1.48 | 1.51633 / 64.1 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -5.0244e-05 | -1.5307e-06 | 1.285e-07 | -4.0856e-09 |  |
| 15 | 0 | -5.5905e-05 | -6.0911e-07 | 8.734e-08 | -2.9149e-09 |  |
| 20 | 2.3816e-10 | 0.00061836 | 1.1095e-05 | 2.4367e-09 | 2.0725e-08 |  |
| 21 | 0 | -0.00036524 | 3.1197e-06 | 5.6824e-07 |  |  |
| 22 | 0 | -0.0006487 | 1.3313e-05 | 8.978e-07 |  |  |
| 23 | 0 | -0.0014557 | 2.2915e-05 | 6.0145e-07 | -1.412e-08 | -5.3338e-09 |
| 24 | 0 | -0.0019963 | 0.00011688 | -4.1738e-06 | 4.4477e-08 | -1.9095e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45 | mm | 0.0258 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 16.7 | mm | 0.0668 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 42.85 | mm | 0.171 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.6 in front of its surface 14. It is surface 14 here, so
  the later surfaces have a number that is higher by one than in the patent.
