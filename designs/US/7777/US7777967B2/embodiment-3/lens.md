# Zoom lens, 11 elements, 5.95 to 28.09 mm, f/2.9 to 5.33

- lens: US7777967B2/embodiment-3
- source: US7777967B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.95 to 28.09
- f_number: 2.9 to 5.33
- half_field_deg: 39.23 to 9.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, camera device and personal digital
assistant". It has 11 elements and 4 aspheric surfaces. The focal length is 5.95 to 28.09 mm at
f/2.9 to 5.33, with a half field of 39.23 to 9.55 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.95 | 2.9 | 39.23 | 31.85 | 1.13 | 1.28 | 3.08 | 1.009861 |
| 2 | 12.89 | not given | not given | 10.9 | 2.99 | 1.2 | 10.28 | 1.005996 |
| 3 | 28.09 | 5.33 | 9.55 | 1.2 | 8.06 | 1.91 | 23.57 | 1.010087 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.381 | 0.98 | 1.835 / 42.98 | element 1 |
| 2 | 8.43 | 5.86 | air |  |
| 3 | -343.182 | 1.26 | 1.7725 / 49.62 | element 2, asphere |
| 4 | 10.06 | 0.81 | air | asphere |
| 5 | 16.785 | 4 | 1.84666 / 23.78 | element 3 |
| 6 | 101.924 | d6 | air |  |
| 7 | 12.095 | 3.49 | 1.72825 / 28.32 | element 4 |
| 8 | 8.247 | 3 | 1.48749 / 70.44 | element 5 |
| 9 | -80.507 | 0.18 | air |  |
| 10 | 11.178 | 2.23 | 1.58913 / 61.25 | element 6, asphere |
| 11 | 93.061 | d11 | air |  |
| 12 | infinity | 2.27 | air | stop |
| 13 | 500 | 0.8 | 1.607 / 27 | element 7, asphere |
| 14 | 9.355 | 5.26 | air |  |
| 15 | 18.493 | 3.25 | 1.5168 / 64.2 | element 8 |
| 16 | -7.018 | 0.8 | 1.835 / 42.98 | element 9 |
| 17 | -38.189 | d17 | air |  |
| 18 | 17.292 | 1.35 | 1.48749 / 70.44 | element 10 |
| 19 | 21.364 | 1.72 | 1.84666 / 23.78 | element 11 |
| 20 | 120.421 | d20 | air |  |
| 21 | infinity | 0.93 | 1.54892 / 69.31 |  |
| 22 | infinity | 0.8 | air |  |
| 23 | infinity | 0.5 | 1.5 / 64 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 5.77285E-06 | 1.43266E-07 | -7.41079E-10 | -6.62589E-12 |
| 4 | 0 | -1.90875E-04 | -1.0911E-06 | 3.73807E-09 | -2.32102E-10 |
| 10 | 0 | -7.78777E-05 | -5.6615E-07 | -6.41683E-09 | -2.9796E-12 |
| 13 | 0 | 3.68142E-05 | 7.08556E-07 | -8.6064E-09 | 2.25241E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.95 | mm | 0.0238 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 12.89 | mm | 0.0516 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 28.09 | mm | 0.112 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
