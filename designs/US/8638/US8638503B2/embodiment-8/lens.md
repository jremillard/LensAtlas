# Zoom lens, 11 elements, 16.146 to 53.86 mm, f/3.64 to 5.75

- lens: US8638503B2/embodiment-8
- source: US8638503B2
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.146 to 53.86
- f_number: 3.64 to 5.75
- half_field_deg: 41.53 to 14.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens and information device incorporating
the same". It has 11 elements and 6 aspheric surfaces. The focal length is 16.146 to 53.86 mm at
f/3.64 to 5.75, with a half field of 41.53 to 14.87 degrees. The table gives 3 positions.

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
| 1 | 16.146 | 3.64 | 41.53 | 0.50072 | 3.48321 | 17.98655 | 5.94076 | 26.7382 | 0.499982 |
| 2 | 29.48 | not given | not given | 10.08202 | 3.16098 | 7.89556 | 2.88738 | 39.32604 | 0.499975 |
| 3 | 53.86 | 5.75 | 14.87 | 26.42607 | 4.17288 | 2.50075 | 1.65198 | 51.63369 | 0.499861 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.57017 | 1.35033 | 1.84666 / 23.78 | element 1 |
| 2 | 35.08789 | 5.69112 | 1.7725 / 49.6 | element 2 |
| 3 | 182.91872 | d3 | air |  |
| 4 | 44.57654 | 0.98972 | 2.001 / 29.13 | element 3 |
| 5 | 10.55643 | 6.75921 | air |  |
| 6 | -44.69477 | 0.80002 | 1.7432 / 49.29 | element 4, asphere |
| 7 | 47.5051 | 1.35366 | air | asphere |
| 8 | 32.75877 | 3.82977 | 1.84666 / 23.78 | element 5 |
| 9 | -32.75877 | d9 | air |  |
| 10 | -24.76086 | 0.8 | 1.6516 / 58.55 | element 6 |
| 11 | -153.4119 | d11 | air |  |
| 12 | infinity | 1.40078 | air | stop |
| 13 | 18.96748 | 3.75245 | 1.51633 / 64.06 | element 7, asphere |
| 14 | -24.25341 | 0.09999 | air | asphere |
| 15 | 18.77954 | 4.04255 | 1.51742 / 52.43 | element 8 |
| 16 | -18.77954 | 1.3999 | 1.834 / 37.16 | element 9 |
| 17 | 18.77954 | d17 | air |  |
| 18 | 22.71409 | 5.00033 | 1.58913 / 61.15 | element 10, asphere |
| 19 | -20.0266 | 0.10002 | air | asphere |
| 20 | 56.47649 | 0.79994 | 1.90366 / 31.32 | element 11 |
| 21 | 17.45296 | d21 | air |  |
| 22 | infinity | 0.7 | 1.5377 / 66.6 |  |
| 23 | infinity | 1.5 | air |  |
| 24 | infinity | 0.7 | 1.5 / 64 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.85564E-05 | -1.21095E-06 | 1.11349E-08 | -5.45944E-11 |
| 7 | 0 | 1.9698E-06 | -1.11409E-06 | 8.66619E-09 | -3.95187E-11 |
| 13 | 0 | -4.43923E-06 | -9.17767E-08 | 4.02177E-09 | -1.68198E-10 |
| 14 | 0 | 2.83464E-05 | -2.28005E-07 | 6.99371E-09 | -2.00528E-10 |
| 18 | -0.455153 | -2.95253E-05 | 2.34405E-08 | -4.17936E-09 | 2.54752E-12 |
| 19 | -0.6679 | 2.33181E-05 | 4.12081E-08 | -4.20511E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.146 | mm | 0.0646 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 29.48 | mm | 0.118 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 53.86 | mm | 0.215 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Space d9 at position 2: the patent prints 3.6098. With that the focal length is 29.28 mm. With
  3.16098 the focal length and the focus are those of the other positions and of the print, so a
  digit 1 is missing and 3.16098 is used.
