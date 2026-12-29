# Zoom lens, 13 elements, 1 to 16.17 mm, f/1.65 to 2.56

- lens: US6084722A/example-4
- source: US6084722A
- example: Example 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 16.17
- f_number: 1.65 to 2.56
- half_field_deg: 27.95 to 1.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type and image pickup
apparatus". It has 13 elements and 2 aspheric surfaces. The focal length is 1 to 16.17 mm at f/1.65
to 2.56, with a half field of 27.95 to 1.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 27.95 | 0.17 | 7.84 | 4.29 | 0.71 | 0.294711 |
| 2 | 7.54 | not given | not given | 6.51 | 1.5 | 3.37 | 1.62 | 0.297391 |
| 3 | 16.17 | 2.56 | 1.9 | 7.72 | 0.29 | 4.34 | 0.66 | 0.291275 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.653 | 0.3 | 1.84666 / 23.8 | element 1 |
| 2 | 7.523 | 0.97 | 1.603112 / 60.7 | element 2 |
| 3 | -416.748 | 0.04 | air |  |
| 4 | 7.316 | 0.58 | 1.696797 / 55.5 | element 3 |
| 5 | 19.439 | d5 | air |  |
| 6 | 10.083 | 0.16 | 1.882997 / 40.8 | element 4 |
| 7 | 1.603 | 0.5 | air |  |
| 8 | -60.854 | 0.16 | 1.51633 / 64.2 | element 5 |
| 9 | 7.974 | 0.28 | air |  |
| 10 | -3.479 | 0.16 | 1.696797 / 55.5 | element 6 |
| 11 | 15.758 | 0.09 | air |  |
| 12 | 4.958 | 0.41 | 1.84666 / 23.8 | element 7 |
| 13 | -10.601 | d13 | air |  |
| 14 | infinity | 0.57 | air | stop |
| 15 | -5.867 | 0.14 | 1.834807 / 42.7 | element 8 |
| 16 | 6.863 | 0.32 | 1.761821 / 26.5 | element 9 |
| 17 | 23.981 | 0.12 | air |  |
| 18 | 6.517 | 0.85 | 1.583126 / 59.4 | element 10, asphere |
| 19 | -4.157 | d19 | air |  |
| 20 | 7.052 | 0.51 | 1.583126 / 59.4 | element 11, asphere |
| 21 | -41.343 | 0.03 | air |  |
| 22 | 5.242 | 0.18 | 1.84666 / 23.8 | element 12 |
| 23 | 2.897 | 0.96 | 1.48749 / 70.2 | element 13 |
| 24 | -7.764 | d24 | air |  |
| 25 | infinity | 0.35 | 1.51633 / 64.2 |  |
| 26 | infinity | 0.71 | air |  |
| 27 | infinity | 0.24 | 1.55 / 60 |  |
| 28 | infinity | 3.54 | 1.58913 / 61.2 |  |
| 29 | infinity | 0.43 | 1.52 / 64 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | -0.221619 | -4.81032E-03 | 2.05513E-04 | -2.71163E-05 | 4.18003E-06 |
| 20 | 7.40348 | -3.43416E-03 | -3.13052E-04 | 2.96948E-05 | -1.47558E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 7.54 | mm | 0.0302 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 16.17 | mm | 0.0647 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
