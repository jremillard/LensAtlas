# Zoom lens, 11 elements, 4.7 to 18.1 mm, f/2.8 to 4.7

- lens: US7408583B2/example-5
- source: US7408583B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 18.1
- f_number: 2.8 to 4.7
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Camera, Inc. from the patent "Taking lens apparatus". It has 11
elements and 5 aspheric surfaces. The focal length is 4.7 to 18.1 mm at f/2.8 to 4.7. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 2.8 | not given | 1.272 | 17.792 | 0.5 | 2.392 | 1.190702 |
| 2 | 8.93 | 3.7 | not given | 2.425 | 6.354 | 5.652 | 7.526 | 1.191878 |
| 3 | 18.1 | 4.7 | not given | 1.2 | 0.891 | 0.5 | 19.365 | 1.198753 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.033 | 0.9 | 1.85 / 40.04 | element 1 |
| 2 | 9.233 | 2.5 | air |  |
| 3 | infinity | 9.7 | air |  |
| 4 | infinity | d4 | air |  |
| 5 | -65.417 | 1.1 | 1.522 / 52.2 | element 2, asphere |
| 6 | 9.765 | 1.053 | air | asphere |
| 7 | 11.793 | 1.5 | 1.80518 / 25.43 | element 3 |
| 8 | 38.129 | d8 | air |  |
| 9 | 147.242 | 2.004 | 1.67 / 57.07 | element 4 |
| 10 | -10.505 | 0.01 | 1.514 / 42.83 | element 5 |
| 11 | -10.505 | 0.8 | 1.84666 / 23.82 | element 6 |
| 12 | -18.332 | d12 | air |  |
| 13 | infinity | 0.722 | air |  |
| 14 | 7.371 | 2.439 | 1.51823 / 58.96 | element 7 |
| 15 | 19.562 | 1.25 | air |  |
| 16 | 9.05 | 4.9 | 1.6398 / 34.55 | element 8 |
| 17 | -6.01 | 0.01 | 1.514 / 42.83 | element 9 |
| 18 | -6.01 | 1.2 | 1.80358 / 25.38 | element 10 |
| 19 | 5.137 | d19 | air | asphere |
| 20 | -18.506 | 2 | 1.522 / 52.2 | element 11, asphere |
| 21 | -5.511 | 0.6 | air | asphere |
| 22 | infinity | 1.667 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 6.4563886E-04 | -2.5558214E-05 | 5.9377128E-07 | -6.1695977E-09 |
| 6 | 0 | 5.6044458E-04 | -2.5343628E-05 | 4.99996E-07 | -4.3643694E-09 |
| 19 | 0 | 9.0531135E-04 | 5.5915513E-05 | -9.4268236E-07 | 0 |
| 20 | 0 | -6.5479574E-04 | 1.4758923E-04 | -1.0576555E-05 | 1.1273233E-07 |
| 21 | 0 | 1.2239465E-03 | 6.8628623E-05 | -4.4116659E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 8.93 | mm | 0.0357 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 18.1 | mm | 0.0724 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
