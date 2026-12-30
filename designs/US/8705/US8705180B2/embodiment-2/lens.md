# Zoom lens, 11 elements, 16.146 to 53.851 mm, f/3.6 to 5.77

- lens: US8705180B2/embodiment-2
- source: US8705180B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.146 to 53.851
- f_number: 3.6 to 5.77
- half_field_deg: 42.87 to 14.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, imaging device and information
device". It has 11 elements and 6 aspheric surfaces. The focal length is 16.146 to 53.851 mm at
f/3.6 to 5.77, with a half field of 42.87 to 14.47 degrees. The table gives 3 positions.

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
| 1 | 16.146 | 3.6 | 42.87 | 0.44012 | 3.7407 | 18.45697 | 5.92655 | 28.29985 | 0.499966 |
| 2 | 29.4864 | not given | not given | 8.55784 | 3.93725 | 8.08099 | 3.05743 | 41.24833 | 0.499935 |
| 3 | 53.8513 | 5.77 | 14.47 | 22.14102 | 4.34529 | 2.59987 | 1.65001 | 54.53266 | 0.499901 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.11718 | 1.29999 | 1.84666 / 23.78 | element 1 |
| 2 | 31.73933 | 5.57706 | 1.6968 / 55.53 | element 2 |
| 3 | 190.09719 | d3 | air |  |
| 4 | 55.24695 | 0.97008 | 2.001 / 29.13 | element 3 |
| 5 | 10.53158 | 7.00758 | air |  |
| 6 | -37.69153 | 0.8 | 1.6935 / 53.18 | element 4, asphere |
| 7 | 39.79764 | 0.12 | air | asphere |
| 8 | 35.75261 | 4.22772 | 1.84666 / 23.78 | element 5 |
| 9 | -27.02142 | d9 | air |  |
| 10 | -22.16816 | 0.8 | 1.603 / 65.44 | element 6 |
| 11 | -68.86241 | d11 | air |  |
| 12 | infinity | 1.4502 | air | stop |
| 13 | 17.70983 | 4.9951 | 1.51633 / 64.06 | element 7, asphere |
| 14 | -25.76032 | 0.1 | air | asphere |
| 15 | 24.82196 | 3.73181 | 1.53172 / 48.84 | element 8 |
| 16 | -18.83887 | 1.44999 | 1.834 / 37.16 | element 9 |
| 17 | 19.93203 | d17 | air |  |
| 18 | 18.95445 | 5.3 | 1.58913 / 61.15 | element 10, asphere |
| 19 | -22.79198 | 0.1 | air | asphere |
| 20 | 46.1065 | 0.8 | 1.90366 / 31.32 | element 11 |
| 21 | 16.80062 | d21 | air |  |
| 22 | infinity | 0.7 | 1.5377 / 66.6 |  |
| 23 | infinity | 1.5 | air |  |
| 24 | infinity | 0.7 | 1.5 / 64 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -6.13912E-05 | 6.02764E-07 | -3.68927E-09 | -5.86282E-12 |
| 7 | 0 | -9.55771E-05 | 6.67024E-07 | -5.78157E-09 | 3.44512E-12 |
| 13 | 0 | -2.21195E-05 | -1.07672E-06 | 1.98544E-08 | -3.47093E-10 |
| 14 | 0 | 5.12674E-06 | -9.9431E-07 | 1.53589E-08 | -2.789E-10 |
| 18 | -1.2879 | -1.57778E-05 | -7.80973E-08 | -8.69905E-10 | 3.89552E-12 |
| 19 | 0.98584 | 4.43195E-05 | 5.66872E-08 | -2.64609E-09 | 1.33387E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.146 | mm | 0.0646 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 29.4864 | mm | 0.118 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 53.8513 | mm | 0.215 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
