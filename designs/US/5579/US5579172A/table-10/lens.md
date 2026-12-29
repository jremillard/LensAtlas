# Zoom lens, 23 elements, 8.75 to 127 mm, f/1.72 to 2.13

- lens: US5579172A/table-10
- source: US5579172A
- example: Table 10, in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 127
- f_number: 1.72 to 2.13
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 23 elements and 2
aspheric surfaces. The focal length is 8.75 to 127 mm at f/1.72 to 2.13. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d18 | d21 |
|---|---|---|---|---|---|---|
| 1 | 8.75 | 1.72 | not given | 0.7161 | 46.5657 | 5.1631 |
| 2 | 40 | not given | not given | 34.1772 | 8.2694 | 9.9982 |
| 3 | 127 | 2.13 | not given | 45.2766 | 2.884 | 4.2842 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -322.513 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 176.425 | 2.13 | air |  |
| 3 | 205.888 | 0.03 | 1.49521 / 56.3 | element 2, asphere |
| 4 | 205.888 | 9.7 | 1.43875 / 95 | element 3 |
| 5 | -126.136 | 6.74 | air |  |
| 6 | 91.305 | 8.25 | 1.59319 / 67.9 | element 4 |
| 7 | -660.378 | 0.1 | air |  |
| 8 | 53.727 | 8.1 | 1.59319 / 67.9 | element 5 |
| 9 | 191.954 | d9 | air |  |
| 10 | 73.337 | 0.8 | 1.90265 / 35.8 | element 6 |
| 11 | 12.235 | 5.5 | air |  |
| 12 | -37.648 | 1.8 | 1.86074 / 23 | element 7 |
| 13 | -22.32 | 0.8 | 1.7481 / 52.3 | element 8 |
| 14 | 35.012 | 0.3 | 1.49521 / 56.3 | element 9 |
| 15 | 35.012 | 0.1 | air | asphere |
| 16 | 24.512 | 6.8 | 1.6175 / 30.8 | element 10 |
| 17 | -12.853 | 0.8 | 1.80411 / 46.4 | element 11 |
| 18 | -53.955 | d18 | air |  |
| 19 | -24.527 | 0.9 | 1.77279 / 49.4 | element 12 |
| 20 | 55.283 | 2.65 | 1.86074 / 23 | element 13 |
| 21 | -214.676 | d21 | air |  |
| 22 | -67.745 | 3.45 | 1.4645 / 65.8 | element 14 |
| 23 | -27.963 | 0.1 | air |  |
| 24 | 51.651 | 5.2 | 1.4645 / 65.8 | element 15 |
| 25 | -81.356 | 0.1 | air |  |
| 26 | 64.792 | 7.1 | 1.4645 / 65.8 | element 16 |
| 27 | -38.604 | 1.2 | 1.86994 / 39.8 | element 17 |
| 28 | -126.586 | 36.26 | air |  |
| 29 | 40.874 | 6 | 1.4645 / 65.8 | element 18 |
| 30 | -56.383 | 0.7 | air |  |
| 31 | -71.332 | 1 | 1.86994 / 39.8 | element 19 |
| 32 | 31.81 | 7.6 | 1.4645 / 65.8 | element 20 |
| 33 | -43.593 | 0.1 | air |  |
| 34 | 124.299 | 5.4 | 1.50137 / 56.5 | element 21 |
| 35 | -28.945 | 1 | 1.84042 / 43.3 | element 22 |
| 36 | -119.274 | 0.1 | air |  |
| 37 | 28.648 | 4.4 | 1.4645 / 65.8 | element 23 |
| 38 | 457.701 | 10 | air |  |
| 39 | infinity | 30 | 1.60342 / 38.1 |  |
| 40 | infinity | 16.2 | 1.5168 / 64.1 |  |
| 41 | infinity | 1.52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.6356E-07 | 1.8109E-11 | -1.7028E-14 |
| 15 | 0 | -2.6178E-05 | 5.3831E-08 | -9.2878E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | lens table of Table 10 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Table 10 in text.md |
| f_3 | focal length | position 3 | 127 | mm | 0.508 | printed | lens table of Table 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
