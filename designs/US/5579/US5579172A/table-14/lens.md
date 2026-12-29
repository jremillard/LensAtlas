# Zoom lens, 23 elements, 8.75 to 127 mm, f/1.71 to 2.24

- lens: US5579172A/table-14
- source: US5579172A
- example: Table 14, in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 127
- f_number: 1.71 to 2.24
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 23 elements and 2
aspheric surfaces. The focal length is 8.75 to 127 mm at f/1.71 to 2.24. The table gives 3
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

| position | focal length | F-number | half field (deg) | d9 | d19 | d22 |
|---|---|---|---|---|---|---|
| 1 | 8.75 | 1.71 | not given | 0.6404 | 39.2006 | 7.4568 |
| 2 | 40 | not given | not given | 30.2392 | 5.5242 | 11.5344 |
| 3 | 127 | 2.24 | not given | 39.6871 | 3.6354 | 3.9752 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -978.501 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 118.936 | 2.3 | air |  |
| 3 | 133.153 | 0.1 | 1.49521 / 56.3 | element 2, asphere |
| 4 | 142.776 | 10.75 | 1.43875 / 95 | element 3 |
| 5 | -155.227 | 7.12 | air |  |
| 6 | 85.648 | 9.2 | 1.59319 / 67.9 | element 4 |
| 7 | -398.42 | 0.1 | air |  |
| 8 | 47.447 | 7.75 | 1.59319 / 67.9 | element 5 |
| 9 | 149.649 | d9 | air |  |
| 10 | 169.263 | 0.9 | 1.90265 / 35.8 | element 6 |
| 11 | 12.563 | 5.3 | air |  |
| 12 | -30.363 | 2.75 | 1.86074 / 23 | element 7 |
| 13 | -15.603 | 0.9 | 1.7481 / 52.3 | element 8 |
| 14 | 50.801 | 0.14 | 1.49521 / 56.3 | element 9 |
| 15 | 37.232 | 0.1 | air | asphere |
| 16 | 32.336 | 5.6 | 1.6175 / 30.8 | element 10 |
| 17 | -18.364 | 1.1 | air |  |
| 18 | -14.718 | 1 | 1.84042 / 43.3 | element 11 |
| 19 | -28.462 | d19 | air |  |
| 20 | -25.695 | 0.9 | 1.80411 / 46.4 | element 12 |
| 21 | 46.681 | 2.45 | 1.86074 / 23 | element 13 |
| 22 | -204.906 | d22 | air |  |
| 23 | -65.56 | 2.7 | 1.4645 / 65.8 | element 14 |
| 24 | -30.84 | 0.1 | air |  |
| 25 | 63.507 | 3.85 | 1.4645 / 65.8 | element 15 |
| 26 | -117.968 | 0.1 | air |  |
| 27 | 57.777 | 7.25 | 1.4645 / 65.8 | element 16 |
| 28 | -36.073 | 1.7 | 1.86994 / 39.8 | element 17 |
| 29 | -78.383 | 35.91 | air |  |
| 30 | 36.172 | 6.4 | 1.4645 / 65.8 | element 18 |
| 31 | -55.826 | 0.7 | air |  |
| 32 | -78.182 | 1.5 | 1.86994 / 39.8 | element 19 |
| 33 | 27.506 | 7 | 1.4645 / 65.8 | element 20 |
| 34 | -52.824 | 0.1 | air |  |
| 35 | 204.671 | 5.4 | 1.50137 / 56.5 | element 21 |
| 36 | -26.524 | 1.5 | 1.84042 / 43.3 | element 22 |
| 37 | -84.293 | 0.1 | air |  |
| 38 | 29.647 | 4.6 | 1.4645 / 65.8 | element 23 |
| 39 | -441.751 | 10 | air |  |
| 40 | infinity | 30 | 1.60342 / 38.1 |  |
| 41 | infinity | 16.2 | 1.5168 / 64.1 |  |
| 42 | infinity | 1.32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.6356E-07 | 1.8109E-11 | -1.7028E-14 |
| 15 | 0 | -4.7228E-05 | 4.1317E-08 | -1.6405E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | lens table of Table 14 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Table 14 in text.md |
| f_3 | focal length | position 3 | 127 | mm | 0.508 | printed | lens table of Table 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
