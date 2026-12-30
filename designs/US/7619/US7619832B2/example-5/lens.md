# Zoom lens, 7 elements, 6.01 to 11.99 mm, f/3.55 to 4.77

- lens: US7619832B2/example-5
- source: US7619832B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.01 to 11.99
- f_number: 3.55 to 4.77
- half_field_deg: 30.55 to 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Imaging apparatus". It has 7 elements and 4
aspheric surfaces. The focal length is 6.01 to 11.99 mm at f/3.55 to 4.77, with a half field of
30.55 to 16.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 6.01 | 3.55 | 30.55 | 9.85 | 5 | 0.948855 |
| 2 | 9.75 | not given | not given | 3.04 | 7.35 | 0.954176 |
| 3 | 11.99 | 4.77 | 16.5 | 1 | 8.76 | 0.948971 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.377 | 1 | 1.6968 / 55.5 | element 1 |
| 2 | 8.661 | 3.2 | air |  |
| 3 | infinity | 12 | 1.7725 / 49.6 |  |
| 4 | infinity | 0.72 | air |  |
| 5 | -11.096 | 1.5 | 1.84666 / 23.9 | element 2 |
| 6 | -9.619 | 0.6 | 1.48749 / 70.2 | element 3 |
| 7 | 53.531 | d7 | air |  |
| 8 | infinity | 0.3 | air | stop |
| 9 | 4.117 | 2.1 | 1.6935 / 53.2 | element 4, asphere |
| 10 | -136.716 | 0.3 | air | asphere |
| 11 | -1001.639 | 1 | 1.80518 / 25.4 | element 5 |
| 12 | 3.673 | 0.2 | air |  |
| 13 | 5.134 | 1.6 | 1.64769 / 33.8 | element 6 |
| 14 | -31.878 | d14 | air |  |
| 15 | -8.349 | 0.8 | 1.58306 / 30.2 | element 7, asphere |
| 16 | -11.353 | 1.2 | air | asphere |
| 17 | infinity | 1.25 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0.0339452 | 2.47151E-05 | 1.70872E-04 | -4.04778E-05 | 6.93891E-06 |
| 10 | -3522.43 | 2.21925E-03 | 1.25471E-04 | 3.61107E-05 | 6.0943E-07 |
| 15 | -17.332 | 1.40872E-04 | 3.09883E-04 | 0 | 0 |
| 16 | -143.76 | -1.34966E-03 | 4.76635E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.01 | mm | 0.024 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 9.75 | mm | 0.039 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 11.99 | mm | 0.048 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
