# Zoom lens, 11 elements, 16.195 to 45.75 mm, f/3.63 to 5.86

- lens: US8705180B2/embodiment-4
- source: US8705180B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.195 to 45.75
- f_number: 3.63 to 5.86
- half_field_deg: 42.7 to 16.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, imaging device and information
device". It has 11 elements and 6 aspheric surfaces. The focal length is 16.195 to 45.75 mm at
f/3.63 to 5.86, with a half field of 42.7 to 16.94 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d17 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.1945 | 3.62882 | 42.6984 | 0.44 | 2.92021 | 16.99152 | 5.50038 | 26.57554 | 0.500006 |
| 2 | 27.2202 | not given | not given | 3.12474 | 3.87145 | 7.10888 | 2.77435 | 38.89238 | 0.500008 |
| 3 | 45.7501 | 5.85754 | 16.9438 | 13.6465 | 4.13333 | 2.6 | 1.65 | 48.19625 | 0.500004 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.0463 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 24.61909 | 5.03061 | 1.6968 / 55.53 | element 2 |
| 3 | 136.0867 | d3 | air |  |
| 4 | 66.82379 | 0.97 | 2.001 / 29.13 | element 3 |
| 5 | 10.1362 | 6.58248 | air |  |
| 6 | -27.0814 | 0.8 | 1.6935 / 53.18 | element 4, asphere |
| 7 | 42.28382 | 0.1 | air | asphere |
| 8 | 36.12687 | 4.06747 | 1.84666 / 23.78 | element 5 |
| 9 | -23.91703 | d9 | air |  |
| 10 | -19.22723 | 0.8 | 1.603 / 65.44 | element 6 |
| 11 | -40.79376 | d11 | air |  |
| 12 | infinity | 1.45 | air | stop |
| 13 | 15.53437 | 3.73586 | 1.51633 / 64.06 | element 7, asphere |
| 14 | -28.31772 | 0.1 | air | asphere |
| 15 | 26.51545 | 3.96987 | 1.53172 / 48.84 | element 8 |
| 16 | -16.08335 | 1.45 | 1.834 / 37.16 | element 9 |
| 17 | 21.49926 | d17 | air |  |
| 18 | 18.61811 | 5.28649 | 1.58913 / 61.15 | element 10, asphere |
| 19 | -19.32644 | 0.1 | air | asphere |
| 20 | 50.34422 | 0.82401 | 1.90366 / 31.32 | element 11 |
| 21 | 15.67976 | d21 | air |  |
| 22 | infinity | 0.7 | 1.5377 / 66.6 |  |
| 23 | infinity | 1.5 | air |  |
| 24 | infinity | 0.7 | 1.5 / 64 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -2.62797E-05 | 2.15039E-07 | 1.25881E-09 | -3.37339E-11 | -5.96466E-14 |
| 7 | 0 | -6.94415E-05 | 2.98647E-07 | -1.81245E-09 | -2.26671E-11 | 0 |
| 13 | 0 | -1.84404E-05 | -9.86481E-08 | 1.21421E-09 | -2.38227E-11 | 0 |
| 14 | 0 | 9.50545E-06 | 8.22895E-08 | -9.41319E-10 | -1.57178E-11 | 0 |
| 18 | -4.00213 | 5.35275E-06 | -6.14576E-08 | -3.35757E-09 | 3.63892E-11 | 0 |
| 19 | -0.0203 | 4.11207E-05 | 6.45731E-08 | -4.12993E-09 | 4.1149E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.1945 | mm | 0.0648 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 27.2202 | mm | 0.109 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 45.7501 | mm | 0.183 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
