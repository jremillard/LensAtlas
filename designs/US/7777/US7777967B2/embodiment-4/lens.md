# Zoom lens, 10 elements, 5.95 to 28.09 mm, f/3.17 to 5.25

- lens: US7777967B2/embodiment-4
- source: US7777967B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 28.09
- f_number: 3.17 to 5.25
- half_field_deg: 39.42 to 9.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera device and personal digital
assistant". It has 10 elements and 5 aspheric surfaces. The focal length is 5.95 to 28.09 mm at
f/3.17 to 5.25, with a half field of 39.42 to 9.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.95 | 3.17 | 39.42 | 33.41 | 1 | 1.64 | 3.09 | 0.997797 |
| 2 | 12.9 | not given | not given | 11.37 | 2.26 | 1.61 | 11.78 | 0.980703 |
| 3 | 28.09 | 5.25 | 9.68 | 1.03 | 5.97 | 2.63 | 28.21 | 1.005123 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.332 | 1.31 | 1.7725 / 49.62 | element 1 |
| 2 | 8.311 | 5.55 | air |  |
| 3 | 975.319 | 1.08 | 1.7725 / 49.62 | element 2, asphere |
| 4 | 10.293 | 1.04 | air | asphere |
| 5 | 22.119 | 2.35 | 1.84666 / 23.78 | element 3 |
| 6 | 399.235 | d6 | air |  |
| 7 | 13.558 | 3.12 | 1.72825 / 28.32 | element 4 |
| 8 | 10.304 | 3 | 1.48749 / 70.44 | element 5 |
| 9 | -95.784 | 1.9 | air |  |
| 10 | 10.029 | 2.69 | 1.58913 / 61.25 | element 6, asphere |
| 11 | 89.866 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 500 | 0.8 | 1.607 / 27 | element 7, asphere |
| 14 | 8.505 | 6.05 | air |  |
| 15 | 11.333 | 3.82 | 1.5168 / 64.2 | element 8 |
| 16 | -8.099 | 0.8 | 1.834 / 37.34 | element 9 |
| 17 | 258.976 | d17 | air |  |
| 18 | 37.005 | 1.92 | 1.84666 / 23.78 | element 10, asphere |
| 19 | -50.029 | d19 | air |  |
| 20 | infinity | 0.93 | 1.54892 / 69.31 |  |
| 21 | infinity | 0.8 | air |  |
| 22 | infinity | 0.5 | 1.5 / 64 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.25588E-05 | -3.09028E-07 | 2.24626E-08 | -1.69239E-10 |
| 4 | 0 | -2.22719E-04 | -2.65814E-06 | 6.13052E-08 | -7.1159E-10 |
| 10 | 0 | -5.67844E-05 | -1.14558E-06 | 1.38465E-09 | -1.05783E-10 |
| 13 | 0 | -5.63408E-05 | 3.52892E-06 | -1.01261E-07 | 2.88418E-09 |
| 18 | 0 | -1.67335E-05 | -3.17407E-07 | 1.85817E-08 | -2.09279E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 12.9 | mm | 0.0516 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 28.09 | mm | 0.112 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
