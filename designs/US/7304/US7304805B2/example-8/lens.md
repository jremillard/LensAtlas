# Zoom lens, 19 elements, 72.09 to 194.01 mm, f/2.95 to 2.96

- lens: US7304805B2/example-8
- source: US7304805B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.09 to 194.01
- f_number: 2.95 to 2.96
- half_field_deg: 16.7 to 6.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 19 elements and one aspheric surface. The focal length is 72.09 to
194.01 mm at f/2.95 to 2.96, with a half field of 16.7 to 6.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 27.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d19 | d24 | d38 |
|---|---|---|---|---|---|---|---|---|
| 1 | 72.09 | 2.95 | 16.7 | 6.01 | 4.44 | 30.02 | 11.24 | 40.213983 |
| 2 | not given | not given | not given | 16.11 | 10.89 | 23.72 | 0.97 | 40.411243 |
| 3 | 194.01 | 2.96 | 6.35 | 30.1 | 20.33 | 0.51 | 0.76 | 41.545386 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | air |  |
| 2 | 249.563 | 1.69 | 1.805181 / 25.4 | element 1 |
| 3 | 132.976 | 1.01 | air |  |
| 4 | 148.933 | 8.69 | 1.48749 / 70.2 | element 2 |
| 5 | -295.554 | 0.1 | air |  |
| 6 | 82.715 | 5.71 | 1.48749 / 70.2 | element 3 |
| 7 | 194.445 | d7 | air |  |
| 8 | 57.47 | 1.92 | 1.846659 / 23.8 | element 4 |
| 9 | 48.542 | 0.84 | air |  |
| 10 | 51.827 | 8.03 | 1.48749 / 70.2 | element 5 |
| 11 | 1277.751 | 0 | air |  |
| 12 | infinity | d12 | air |  |
| 13 | -488.702 | 1.28 | 1.804 / 46.6 | element 6 |
| 14 | 34.917 | 6.02 | air |  |
| 15 | -86.952 | 1.31 | 1.48749 / 70.2 | element 7 |
| 16 | 37.232 | 4.07 | 1.846658 / 23.9 | element 8 |
| 17 | 346.673 | 2.76 | air |  |
| 18 | -65.344 | 4.63 | 1.729157 / 54.7 | element 9 |
| 19 | -2002.69 | d19 | air |  |
| 20 | 173.365 | 6.9 | 1.696797 / 55.5 | element 10 |
| 21 | -60.742 | 0.15 | air |  |
| 22 | -307.995 | 4.59 | 1.48749 / 70.2 | element 11 |
| 23 | -40.369 | 1.45 | 1.834 / 37.2 | element 12 |
| 24 | -180.725 | d24 | air |  |
| 25 | 64.378 | 3.18 | 1.804 / 46.6 | element 13 |
| 26 | 243.834 | 3 | air |  |
| 27 | infinity | 0.5 | air | stop |
| 28 | 37.204 | 6.38 | 1.51633 / 64.2 | element 14 |
| 29 | -344.455 | 1 | 1.620041 / 36.3 | element 15 |
| 30 | 34.342 | 5.5 | air |  |
| 31 | infinity | 38.09 | air |  |
| 32 | 126.74 | 5.12 | 1.517417 / 52.4 | element 16 |
| 33 | -74.764 | 12.73 | air |  |
| 34 | -42.8 | 1.23 | 1.834 / 37.2 | element 17 |
| 35 | -107.397 | 0.15 | air |  |
| 36 | 123.796 | 3.87 | 1.743412 / 49.3 | element 18 |
| 37 | 4109.991 | 0.9 | 1.63555 / 22.7 | element 19 |
| 38 | 3846.831 | d38 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 38 | 0 | 1.25987E-07 | -1.29985E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.09 | mm | 0.288 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 194.01 | mm | 0.97 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 118.27 mm for position 2, the geometric mean of the two ends. The printed spaces
  give 98.9 mm.
