# Zoom lens, 19 elements, 16.5 to 48.5 mm

- lens: US9250421B2/table-2
- source: US9250421B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 48.5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "Zoom lens". It has 19 elements and 4
aspheric surfaces. The focal length is 16.5 to 48.5 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d25 | d28 | d31 | d34 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.5 | not given | not given | 1.21 | 19.85 | 0.5 | 5.05 | 2.31 | 6.13 | 17.7 |
| 2 | 30 | not given | not given | 14.13 | 7.41 | 3.4 | 2.15 | 1.67 | 6.77 | 27.71 |
| 3 | 48.5 | not given | not given | 28.04 | 1.55 | 4.1 | 1.46 | 1.52 | 6.92 | 35.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 255.8468 | 2 | 1.8467 / 23.8 | element 1 |
| 2 | 78.1198 | 6.03 | 1.7292 / 54.7 | element 2 |
| 3 | 675 | 0.15 | air |  |
| 4 | 48.5342 | 6 | 1.7725 / 49.6 | element 3 |
| 5 | 121.3923 | d5 | air |  |
| 6 | 100.3003 | 1.9 | 1.8047 / 40.9 | element 4, asphere |
| 7 | 13.1814 | 7.7 | air |  |
| 8 | -23.9577 | 1.2 | 1.881 / 40.2 | element 5 |
| 9 | 100.7248 | 1.06 | air |  |
| 10 | 49.0696 | 5.91 | 1.8052 / 25.5 | element 6 |
| 11 | -21.1405 | 0.6 | air |  |
| 12 | -18.1774 | 1.92 | 1.8348 / 42.7 | element 7 |
| 13 | -40.0354 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 42.2909 | 4 | 1.5154 / 63.2 | element 8, asphere |
| 16 | -40.792 | 1.2 | 1.8467 / 23.8 | element 9 |
| 17 | -516.5281 | 0.15 | air |  |
| 18 | 56.116 | 5.16 | 1.6516 / 58.6 | element 10 |
| 19 | -30.337 | d19 | air |  |
| 20 | -81.5934 | 1 | 1.6968 / 55.5 | element 11 |
| 21 | 27.0733 | 0.4 | air |  |
| 22 | 23.9653 | 1.97 | 1.8467 / 23.8 | element 12 |
| 23 | 36.8105 | 0.5 | air |  |
| 24 | 22.2231 | 2.58 | 1.4875 / 70.4 | element 13 |
| 25 | 42.5759 | d25 | air |  |
| 26 | 39.9239 | 1.3 | 1.6838 / 31.6 | element 14, asphere |
| 27 | 18.5145 | 8.1 | 1.497 / 81.6 | element 15 |
| 28 | -23.7564 | d28 | air |  |
| 29 | 191.4336 | 1.74 | 1.8052 / 25.5 | element 16 |
| 30 | -68.157 | 0.8 | 1.7015 / 41.1 | element 17 |
| 31 | 21.8622 | d31 | air |  |
| 32 | 55.7168 | 5.46 | 1.497 / 81.6 | element 18 |
| 33 | -23.0838 | 1.3 | 1.6838 / 31.6 | element 19 |
| 34 | -59.6498 | d34 | air | asphere |
| 35 | infinity | 2 | 1.5168 / 64.2 |  |
| 36 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.4457E-05 | -2.6643E-08 | 0 |
| 15 | 0 | -1.6141E-05 | -3.0208E-08 | 0 |
| 26 | 0 | -3.6495E-05 | -2.4544E-08 | 9.5727E-11 |
| 34 | 0 | -3.3573E-06 | -2.3728E-08 | 5.6692E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
