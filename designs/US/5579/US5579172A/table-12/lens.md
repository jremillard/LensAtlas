# Zoom lens, 23 elements, 8.75 to 127 mm, f/1.71 to 2.23

- lens: US5579172A/table-12
- source: US5579172A
- example: Table 12, in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 127
- f_number: 1.71 to 2.23
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 23 elements and 2
aspheric surfaces. The focal length is 8.75 to 127 mm at f/1.71 to 2.23. The table gives 3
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
| 1 | 8.75 | 1.71 | not given | 0.6445 | 39.1961 | 7.4568 |
| 2 | 40 | not given | not given | 30.2432 | 5.5197 | 11.5344 |
| 3 | 127 | 2.23 | not given | 39.6913 | 3.6309 | 3.9752 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1111.646 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 119.02 | 2.42 | air |  |
| 3 | 134.554 | 0.03 | 1.49521 / 56.3 | element 2, asphere |
| 4 | 134.554 | 10.75 | 1.43875 / 95 | element 3 |
| 5 | -157.481 | 7.22 | air |  |
| 6 | 83.616 | 9.15 | 1.59319 / 67.9 | element 4 |
| 7 | -385.091 | 0.1 | air |  |
| 8 | 47.394 | 7.8 | 1.59319 / 67.9 | element 5 |
| 9 | 140.151 | d9 | air |  |
| 10 | 148.933 | 0.9 | 1.90265 / 35.8 | element 6 |
| 11 | 12.126 | 5.3 | air |  |
| 12 | -39.495 | 2.2 | 1.86074 / 23 | element 7 |
| 13 | -21.065 | 0.9 | 1.7481 / 52.3 | element 8 |
| 14 | 33.561 | 0.3 | 1.49521 / 56.3 | element 9 |
| 15 | 33.561 | 0.1 | air | asphere |
| 16 | 27.15 | 6.9 | 1.6175 / 30.8 | element 10 |
| 17 | -12.176 | 1 | 1.84042 / 43.3 | element 11 |
| 18 | -37.524 | d18 | air |  |
| 19 | -25.695 | 0.9 | 1.80411 / 46.4 | element 12 |
| 20 | 46.681 | 2.45 | 1.86074 / 23 | element 13 |
| 21 | -204.905 | d21 | air |  |
| 22 | -65.56 | 2.7 | 1.4645 / 65.8 | element 14 |
| 23 | -30.84 | 0.1 | air |  |
| 24 | 63.507 | 3.85 | 1.4645 / 65.8 | element 15 |
| 25 | -117.968 | 0.1 | air |  |
| 26 | 57.777 | 7.25 | 1.4645 / 65.8 | element 16 |
| 27 | -36.073 | 1.7 | 1.86994 / 39.8 | element 17 |
| 28 | -78.383 | 35.91 | air |  |
| 29 | 36.172 | 6.4 | 1.4645 / 65.8 | element 18 |
| 30 | -55.826 | 0.7 | air |  |
| 31 | -78.182 | 1.5 | 1.86994 / 39.8 | element 19 |
| 32 | 27.506 | 7 | 1.4645 / 65.8 | element 20 |
| 33 | -52.824 | 0.1 | air |  |
| 34 | 204.671 | 5.4 | 1.50137 / 56.5 | element 21 |
| 35 | -26.524 | 1.5 | 1.84042 / 43.3 | element 22 |
| 36 | -84.293 | 0.1 | air |  |
| 37 | 29.647 | 4.6 | 1.4645 / 65.8 | element 23 |
| 38 | -441.751 | 10 | air |  |
| 39 | infinity | 30 | 1.60342 / 38.1 |  |
| 40 | infinity | 16.2 | 1.5168 / 64.1 |  |
| 41 | infinity | 1.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -2.6356E-07 | 1.8109E-11 | -1.7028E-14 |
| 15 | 0 | -4.5754E-05 | 3.8469E-08 | -1.5146E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | lens table of Table 12 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Table 12 in text.md |
| f_3 | focal length | position 3 | 127 | mm | 0.508 | printed | lens table of Table 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
