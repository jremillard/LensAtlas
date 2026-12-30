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
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d19 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.45 | not given | not given | 0.589 | 16.434 | 9.813 | 3.861 | 5.164 | 0.635833 |
| 2 | 16.7 | not given | not given | 8.36 | 8.663 | 4.084 | 5.905 | 8.851 | 0.620519 |
| 3 | 42.85 | not given | not given | 15.023 | 2 | 0.7 | 8.513 | 9.627 | 0.607217 |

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
| 14 | 13.913 | 1.47 | 1.58913 / 61.2 | element 7, asphere |
| 15 | 58.613 | d15 | air |  |
| 16 | 7.916 | 2.26 | 1.497 / 81.6 | element 8 |
| 17 | 12.587 | 3.15 | 1.92286 / 20.9 | element 9 |
| 18 | 6.371 | 3.12 | 1.58313 / 59.4 | element 10 |
| 19 | 927.306 | d19 | air | asphere |
| 20 | 14.888 | 2.18 | 1.607 / 27 | element 11, asphere |
| 21 | 6.584 | d21 | air | asphere |
| 22 | 106.993 | 2.21 | 1.53175 / 56.66 | element 12, asphere |
| 23 | -11.545 | 0.2 | air | asphere |
| 24 | infinity | 1.48 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.4 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 10 | 0 | -5.0244E-05 | -1.5307E-06 | 1.285E-07 | -4.0856E-09 | 0 |
| 14 | 0 | -5.5905E-05 | -6.0911E-07 | 8.734E-08 | -2.9149E-09 | 0 |
| 19 | 0.00000000023816 | 6.1836E-04 | 1.1095E-05 | 2.4367E-09 | 2.0725E-08 | 0 |
| 20 | 0 | -3.6524E-04 | 3.1197E-06 | 5.6824E-07 | 0 | 0 |
| 21 | 0 | -6.487E-04 | 1.3313E-05 | 8.978E-07 | 0 | 0 |
| 22 | 0 | -1.4557E-03 | 2.2915E-05 | 6.0145E-07 | -1.412E-08 | -5.3338E-09 |
| 23 | 0 | -1.9963E-03 | 1.1688E-04 | -4.1738E-06 | 4.4477E-08 | -1.9095E-09 |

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
