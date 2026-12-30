# Zoom lens, 16 elements, 18.6 to 193.5 mm, f/3.6 to 5.88

- lens: US7532412B2/example-4
- source: US7532412B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 193.5
- f_number: 3.6 to 5.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens having image stabilizing function".
It has 16 elements and 2 aspheric surfaces. The focal length is 18.6 to 193.5 mm at f/3.6 to 5.88.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.6 | not given | 1.84 | 22.8 | 2.89 | 7.35 | 37.7893 |
| 2 | 51.4 | not given | not given | 28.89 | 11.35 | 6.62 | 3.62 | 52.226381 |
| 3 | 193.5 | 5.88 | not given | 58.33 | 2.41 | 9.8 | 0.45 | 61.870852 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.17 | 1.4 | 1.801 / 34.97 | element 1 |
| 2 | 55.36 | 8.69 | 1.497 / 81.54 | element 2 |
| 3 | -305.2 | 0.12 | air |  |
| 4 | 46.72 | 5.97 | 1.487 / 70.23 | element 3 |
| 5 | 132.15 | d5 | air |  |
| 6 | 60.37 | 1.2 | 1.772 / 49.6 | element 4, asphere |
| 7 | 13.66 | 5.03 | air |  |
| 8 | -72.99 | 1 | 1.883 / 40.76 | element 5 |
| 9 | 42.78 | 0.15 | air |  |
| 10 | 20.76 | 4.24 | 1.847 / 23.93 | element 6 |
| 11 | -44.19 | 0.72 | air |  |
| 12 | -25.22 | 1 | 1.804 / 46.57 | element 7 |
| 13 | 43.35 | d13 | air |  |
| 14 | infinity | 1.59 | air | stop |
| 15 | 31.52 | 3.21 | 1.487 / 70.23 | element 8 |
| 16 | -24.1 | 0.07 | air |  |
| 17 | 24.95 | 3.51 | 1.497 / 81.54 | element 9 |
| 18 | -19.95 | 0.9 | 1.805 / 25.42 | element 10 |
| 19 | -76.79 | d19 | air |  |
| 20 | -54.18 | 1.92 | 1.847 / 23.93 | element 11 |
| 21 | -15.27 | 0.8 | 1.772 / 49.6 | element 12 |
| 22 | 41.45 | 5.12 | air |  |
| 23 | -14.22 | 1.2 | 1.713 / 53.87 | element 13 |
| 24 | -29.64 | d24 | air |  |
| 25 | 101.23 | 6.9 | 1.497 / 81.54 | element 14 |
| 26 | -17.01 | 0.1 | air | asphere |
| 27 | 38.39 | 6.34 | 1.487 / 70.23 | element 15 |
| 28 | -28.69 | 0.2 | air |  |
| 29 | -26.11 | 1.63 | 1.834 / 37.16 | element 16 |
| 30 | -183.51 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -18.563 | 1.2877E-05 | -7.0611E-08 | 6.0212E-10 | -2.9916E-12 | 7.2459E-15 |
| 26 | -3.8918 | -8.059E-05 | 3.2158E-07 | -1.1407E-09 | 1.7877E-12 | -1.0661E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 51.4 | mm | 0.206 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 193.5 | mm | 0.774 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
