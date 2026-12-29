# Zoom lens, 18 elements, 31.892 to 175.997 mm, f/4.65 to 5.8

- lens: US5442485A/embodiment-7
- source: US5442485A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.892 to 175.997
- f_number: 4.65 to 5.8
- half_field_deg: 36.11 to 7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 18 elements and
2 aspheric surfaces. The focal length is 31.892 to 175.997 mm at f/4.65 to 5.8, with a half field of
36.11 to 7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 | d24 | d34 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 31.892 | 4.65 | 36.11 | 1 | 16.589 | 10.129 | 8.566 | 2.528 | 43.555709 |
| 2 | 67.98 | 5.1 | 17.63 | 15.613 | 11.257 | 5.127 | 4.877 | 25.485 | 43.535 |
| 3 | 175.997 | 5.8 | 7 | 36.695 | 3.328 | 1 | 1 | 42.936 | 43.452094 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.4464 | 1.1 | 1.84666 / 23.88 | element 1 |
| 2 | 71.0297 | 0.499 | air |  |
| 3 | 79.1678 | 5.35 | 1.713 / 53.84 | element 2 |
| 4 | 3854.6637 | 0.1 | air |  |
| 5 | 50.5349 | 6.047 | 1.497 / 81.61 | element 3 |
| 6 | 368.8916 | d6 | air |  |
| 7 | 356.1937 | 1.2902 | 1.863 / 41.53 | element 4 |
| 8 | 29.732 | 5.2483 | air |  |
| 9 | -5468.0326 | 1.1 | 1.83481 / 42.72 | element 5 |
| 10 | 30.3343 | 0.7968 | air |  |
| 11 | 31.9487 | 4.0985 | 1.84666 / 23.88 | element 6 |
| 12 | -57.5965 | 0.1 | air |  |
| 13 | -58.1871 | 1.1 | 1.795 / 45.29 | element 7 |
| 14 | 55.4327 | d14 | air |  |
| 15 | -35.6623 | 1.1 | 1.589 / 48.61 | element 8 |
| 16 | 35.3865 | 2.1384 | 1.80518 / 25.43 | element 9 |
| 17 | 223.1328 | 1.1987 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 34.9258 | 3.2386 | 1.67 / 57.33 | element 10 |
| 20 | -182.3108 | 0.1 | air |  |
| 21 | 34.2885 | 4.4268 | 1.497 / 81.61 | element 11 |
| 22 | -54.7287 | 0.8321 | air |  |
| 23 | -32.9104 | 1.1 | 1.84666 / 23.88 | element 12, asphere |
| 24 | -2086.8023 | d24 | air |  |
| 25 | 29.2024 | 4.9008 | 1.54072 / 47.2 | element 13 |
| 26 | -70.6983 | 0.15 | air |  |
| 27 | 30.6175 | 1.1 | 1.816 / 46.62 | element 14 |
| 28 | 16.8807 | 0.1 | air |  |
| 29 | 17.1947 | 3.503 | 1.497 / 81.61 | element 15 |
| 30 | 41.2628 | 0.55 | air |  |
| 31 | 49.8084 | 1.9083 | 1.74 / 28.29 | element 16 |
| 32 | 102.3344 | 1.0692 | air |  |
| 33 | -456.1546 | 1.1 | 1.7432 / 49.31 | element 17, asphere |
| 34 | 40.3305 | d34 | air |  |
| 35 | 30.6137 | 1.2716 | 1.497 / 81.61 | element 18 |
| 36 | 31.8695 | d36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 23 | 0 | 1.1729E-06 | 1.1747E-08 | -1.6977E-11 | 1.4873E-13 |
| 33 | 0 | -3.2803E-05 | -5.3269E-08 | 5.6441E-11 | -8.9374E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.892 | mm | 0.128 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 67.98 | mm | 0.272 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 175.997 | mm | 0.704 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
