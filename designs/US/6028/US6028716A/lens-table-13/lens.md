# Zoom lens, 12 elements, 28.86 to 101.58 mm, f/3.06 to 9

- lens: US6028716A/lens-table-13
- source: US6028716A
- example: Lens table 13, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.86 to 101.58
- f_number: 3.06 to 9
- half_field_deg: 36.85 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 2 aspheric
surfaces. The focal length is 28.86 to 101.58 mm at f/3.06 to 9, with a half field of 36.85 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 28.86 | 3.06 | 36.85 | 9.49 | 1.56 | 9.64 | 6.986666 |
| 2 | 54.15 | not given | not given | 5.78 | 5.74 | 3.97 | 25.136011 |
| 3 | 101.58 | 9 | 12.05 | 0.79 | 8.67 | 0.79 | 55.113735 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.89 | 2.85 | 1.51633 / 64.2 | element 1 |
| 2 | -61.28 | 0.84 | air |  |
| 3 | -39.42 | 1.2 | 1.804 / 46.6 | element 2 |
| 4 | 17.9 | 1.07 | air |  |
| 5 | 19.6 | 3.35 | 1.84665 / 23.8 | element 3 |
| 6 | 95.82 | d6 | air |  |
| 7 | 16.21 | 0.9 | 1.84665 / 23.8 | element 4 |
| 8 | 11.92 | 4.8 | 1.48749 / 70.2 | element 5 |
| 9 | -19.85 | 0.9 | 1.84665 / 23.8 | element 6 |
| 10 | -27.78 | d10 | air |  |
| 11 | infinity | 3.5 | air | stop |
| 12 | -26.05 | 2.42 | 1.80518 / 25.4 | element 7, asphere |
| 13 | -45.55 | 0.56 | air |  |
| 14 | -34.59 | 1 | 1.65159 / 58.5 | element 8 |
| 15 | 310.25 | 5.8 | 1.77249 / 49.6 | element 9 |
| 16 | -13.79 | d16 | air | asphere |
| 17 | -28.83 | 2.3 | 1.84665 / 23.8 | element 10 |
| 18 | -20.42 | 0.24 | air |  |
| 19 | -25.56 | 1.3 | 1.69679 / 55.5 | element 11 |
| 20 | -131.56 | 3.53 | air |  |
| 21 | -20.55 | 1.5 | 1.77249 / 49.6 | element 12 |
| 22 | 204.29 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 6.017 | -6.89E-05 | -6.114E-07 | -4.934E-09 |
| 16 | -2.445 | -1.158E-04 | 1.246E-07 | -1.894E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.86 | mm | 0.115 | printed | lens table of Lens table 13 in text.md |
| f_2 | focal length | position 2 | 54.15 | mm | 0.217 | printed | lens table of Lens table 13 in text.md |
| f_3 | focal length | position 3 | 101.58 | mm | 0.406 | printed | lens table of Lens table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
