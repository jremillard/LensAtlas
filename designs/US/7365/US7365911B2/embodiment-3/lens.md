# Zoom lens, 12 elements, 6.49 to 43.15 mm

- lens: US7365911B2/embodiment-3
- source: US7365911B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 43.15
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Zoom lens and image pickup apparatus". It
has 12 elements and 6 aspheric surfaces. The focal length is 6.49 to 43.15 mm. The table gives 3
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
| 1 | 6.49 | not given | not given | 0.7 | 15.125 | 7.565 | 4.389 | 4.119 | 0.619437 |
| 2 | 16.8 | not given | not given | 6.979 | 8.847 | 2.005 | 5.2 | 8.868 | 0.573704 |
| 3 | 43.15 | not given | not given | 12.925 | 2.9 | 0.7 | 2 | 13.373 | 0.572585 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 130.695 | 0.6 | 1.84666 / 23.8 | element 1 |
| 2 | 17.724 | 1.98 | air |  |
| 3 | infinity | 11.92 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 91.833 | 1.87 | 1.497 / 81.6 | element 2 |
| 6 | -21.652 | 0.2 | air |  |
| 7 | 17.995 | 1.92 | 1.72916 / 54.7 | element 3 |
| 8 | -559.659 | d8 | air |  |
| 9 | -59.282 | 0.55 | 1.883 / 40.8 | element 4 |
| 10 | 9.674 | 1.08 | air |  |
| 11 | -13.806 | 0.5 | 1.72916 / 54.7 | element 5 |
| 12 | 9.701 | 1.28 | 1.92286 / 20.9 | element 6 |
| 13 | 369.171 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 12.641 | 1.48 | 1.58313 / 59.4 | element 7, asphere |
| 16 | 48.845 | d16 | air |  |
| 17 | 9.445 | 1.3 | 1.48749 / 70.2 | element 8 |
| 18 | 16.303 | 4.49 | 1.84666 / 23.8 | element 9 |
| 19 | 6.6 | 4.12 | 1.58313 / 59.4 | element 10 |
| 20 | -27.769 | d20 | air | asphere |
| 21 | 90.844 | 2.5 | 1.607 / 27 | element 11, asphere |
| 22 | 10.739 | d22 | air | asphere |
| 23 | 49.869 | 1.87 | 1.53175 / 56.66 | element 12, asphere |
| 24 | -16.489 | 0.7 | air | asphere |
| 25 | infinity | 0.5 | 1.5488 / 67 |  |
| 26 | infinity | 1.8 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0 | -8.8187e-05 | 8.2927e-08 | 2.3552e-08 | -9.9797e-10 |  |
| 20 | 0 | 0.00044347 | -3.5531e-06 | 6.2481e-07 | -1.8157e-08 |  |
| 21 | 0 | 0.00033858 | -2.9803e-05 | 1.8591e-06 | -3.81e-08 |  |
| 22 | 0 | 0.00061105 | -4.8552e-05 | 3.9142e-06 | -9.5812e-08 |  |
| 23 | 0 | -0.00037916 | 8.4644e-05 | -5.7995e-06 | 2.1518e-07 | -5.3338e-09 |
| 24 | 0 | -0.00071053 | 0.00010583 | -5.1279e-06 | 9.4446e-08 | -1.9095e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 16.8 | mm | 0.0672 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 43.15 | mm | 0.173 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent gives the stop only in words, 0.6 in front of its surface 14. It is surface 14 here, so
  the later surfaces have a number that is higher by one than in the patent.
