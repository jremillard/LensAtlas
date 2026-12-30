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
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d19 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | not given | not given | 0.7 | 15.725 | 7.565 | 4.389 | 4.119 | 0.619437 |
| 2 | 16.8 | not given | not given | 6.979 | 9.447 | 2.005 | 5.2 | 8.868 | 0.573704 |
| 3 | 43.15 | not given | not given | 12.925 | 3.5 | 0.7 | 2 | 13.373 | 0.572585 |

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
| 14 | 12.641 | 1.48 | 1.58313 / 59.4 | element 7, asphere |
| 15 | 48.845 | d15 | air |  |
| 16 | 9.445 | 1.3 | 1.48749 / 70.2 | element 8 |
| 17 | 16.303 | 4.49 | 1.84666 / 23.8 | element 9 |
| 18 | 6.6 | 4.12 | 1.58313 / 59.4 | element 10 |
| 19 | -27.769 | d19 | air | asphere |
| 20 | 90.844 | 2.5 | 1.607 / 27 | element 11, asphere |
| 21 | 10.739 | d21 | air | asphere |
| 22 | 49.869 | 1.87 | 1.53175 / 56.66 | element 12, asphere |
| 23 | -16.489 | 0.7 | air | asphere |
| 24 | infinity | 0.5 | 1.5488 / 67 |  |
| 25 | infinity | 1.8 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -8.8187E-05 | 8.2927E-08 | 2.3552E-08 | -9.9797E-10 | 0 |
| 19 | 0 | 4.4347E-04 | -3.5531E-06 | 6.2481E-07 | -1.8157E-08 | 0 |
| 20 | 0 | 3.3858E-04 | -2.9803E-05 | 1.8591E-06 | -3.81E-08 | 0 |
| 21 | 0 | 6.1105E-04 | -4.8552E-05 | 3.9142E-06 | -9.5812E-08 | 0 |
| 22 | 0 | -3.7916E-04 | 8.4644E-05 | -5.7995E-06 | 2.1518E-07 | -5.3338E-09 |
| 23 | 0 | -7.1053E-04 | 1.0583E-04 | -5.1279E-06 | 9.4446E-08 | -1.9095E-09 |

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
