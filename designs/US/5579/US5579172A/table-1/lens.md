# Zoom lens, 22 elements, 8.75 to 127 mm, f/1.72 to 2.25

- lens: US5579172A/table-1
- source: US5579172A
- example: Table 1, in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.75 to 127
- f_number: 1.72 to 2.25
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 22 elements and one
aspheric surface. The focal length is 8.75 to 127 mm at f/1.72 to 2.25. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d17 | d20 |
|---|---|---|---|---|---|---|
| 1 | 8.75 | 1.72 | not given | 0.5664 | 41.3281 | 7.2725 |
| 2 | 40 | not given | not given | 30.164 | 7.653 | 11.35 |
| 3 | 127 | 2.25 | not given | 39.6122 | 5.7641 | 3.7907 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -241.699 | 1.9 | 1.80518 / 25.4 | element 1 |
| 2 | 173.651 | 0.77 | air |  |
| 3 | 155.343 | 0.03 | 1.49521 / 56.3 | element 2, asphere |
| 4 | 155.343 | 11.1 | 1.43875 / 95 | element 3 |
| 5 | -118.36 | 7.17 | air |  |
| 6 | 104.479 | 9.2 | 1.59319 / 67.9 | element 4 |
| 7 | -283.903 | 0.1 | air |  |
| 8 | 47.144 | 8.1 | 1.59319 / 67.9 | element 5 |
| 9 | 175.721 | d9 | air |  |
| 10 | 119.623 | 0.9 | 1.90265 / 35.8 | element 6 |
| 11 | 12.045 | 5.7 | air |  |
| 12 | -41.136 | 3.6 | 1.86074 / 23 | element 7 |
| 13 | -13.2 | 0.9 | 1.7481 / 52.3 | element 8 |
| 14 | 41.306 | 0.1 | air |  |
| 15 | 21.702 | 4.4 | 1.6175 / 30.8 | element 9 |
| 16 | -281.786 | 1 | 1.84042 / 43.3 | element 10 |
| 17 | 125.259 | d17 | air |  |
| 18 | -25.48 | 0.9 | 1.80411 / 46.4 | element 11 |
| 19 | 48.765 | 2.6 | 1.86074 / 23 | element 12 |
| 20 | -191.637 | d20 | air |  |
| 21 | -65.937 | 2.95 | 1.4645 / 65.8 | element 13 |
| 22 | -30.749 | 0.1 | air |  |
| 23 | 63.117 | 4.1 | 1.4645 / 65.8 | element 14 |
| 24 | -115.594 | 0.1 | air |  |
| 25 | 57.813 | 7.1 | 1.4645 / 65.8 | element 15 |
| 26 | -37.21 | 1.2 | 1.86994 / 39.8 | element 16 |
| 27 | -83.331 | 36.88 | air |  |
| 28 | 37.021 | 6.4 | 1.4645 / 65.8 | element 17 |
| 29 | -55.587 | 0.7 | air |  |
| 30 | -76.62 | 1 | 1.86994 / 39.8 | element 18 |
| 31 | 28.748 | 6.9 | 1.4645 / 65.8 | element 19 |
| 32 | -52.949 | 0.1 | air |  |
| 33 | 154.781 | 5.5 | 1.50137 / 56.5 | element 20 |
| 34 | -26.926 | 1 | 1.84042 / 43.3 | element 21 |
| 35 | -91.574 | 0.1 | air |  |
| 36 | 29.882 | 4.6 | 1.4645 / 65.8 | element 22 |
| 37 | -506.12 | 10 | air |  |
| 38 | infinity | 30 | 1.60342 / 38.1 |  |
| 39 | infinity | 16.2 | 1.5168 / 64.1 |  |
| 40 | infinity | 1.23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.9124E-07 | 3.2071E-11 | -1.8226E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.75 | mm | 0.035 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 40 | mm | 0.16 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 127 | mm | 0.508 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
