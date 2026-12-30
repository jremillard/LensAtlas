# Zoom lens, 18 elements, 16.5 to 48.5 mm

- lens: US9250421B2/table-6
- source: US9250421B2
- example: Table 6, in text.md
- type: zoom lens
- elements: 18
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

A zoom lens by SAMSUNG ELECTRONICS CO., LTD. from the patent "Zoom lens". It has 18 elements and 4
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

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d25 | d28 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.5 | not given | not given | 1.2 | 16.46 | 0.5 | 5.05 | 1.73 | 6.45 | 18.21 |
| 2 | 30 | not given | not given | 13.66 | 5.85 | 3.27 | 2.28 | 2.1 | 6.08 | 26.57 |
| 3 | 48.5 | not given | not given | 27.34 | 1.55 | 4.23 | 1.31 | 1.52 | 6.66 | 33.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500 | 2 | 1.8467 / 23.8 | element 1 |
| 2 | 84.537 | 6.83 | 1.7292 / 54.7 | element 2 |
| 3 | -743.1354 | 0.15 | air |  |
| 4 | 42.9256 | 5.79 | 1.7725 / 49.6 | element 3 |
| 5 | 90.3614 | d5 | air |  |
| 6 | 66.0743 | 1.9 | 1.8047 / 40.9 | element 4, asphere |
| 7 | 11.5889 | 7.32 | air |  |
| 8 | -22.0046 | 1.2 | 1.881 / 40.2 | element 5 |
| 9 | 70.5094 | 0.17 | air |  |
| 10 | 37.0293 | 5.49 | 1.8052 / 25.5 | element 6 |
| 11 | -18.6056 | 0.39 | air |  |
| 12 | -16.5592 | 1.2 | 1.8348 / 42.7 | element 7 |
| 13 | -40 | d13 | air |  |
| 14 | infinity | 0.64 | air | stop |
| 15 | 31.1524 | 6.35 | 1.4875 / 70.4 | element 8 |
| 16 | -22.6907 | 1.2 | 1.7552 / 27.5 | element 9 |
| 17 | 105.8132 | 0.16 | air |  |
| 18 | 40.3169 | 5.53 | 1.8047 / 40.9 | element 10, asphere |
| 19 | -28.1621 | d19 | air |  |
| 20 | -98.7094 | 1 | 1.6968 / 55.5 | element 11 |
| 21 | 25.0614 | 0.39 | air |  |
| 22 | 22.3678 | 1.83 | 1.8467 / 23.8 | element 12 |
| 23 | 32.584 | 0.5 | air |  |
| 24 | 23 | 1.82 | 1.4875 / 70.4 | element 13 |
| 25 | 33.6174 | d25 | air |  |
| 26 | 30.8317 | 1.5 | 1.6838 / 31.6 | element 14, asphere |
| 27 | 16.8556 | 7.74 | 1.497 / 81.6 | element 15 |
| 28 | -24.5697 | d28 | air |  |
| 29 | 80.0438 | 1.3 | 1.8348 / 42.7 | element 16 |
| 30 | 22.4577 | d30 | air |  |
| 31 | 39.7121 | 4.18 | 1.497 / 81.6 | element 17 |
| 32 | -50.3503 | 1.5 | 1.6838 / 31.6 | element 18 |
| 33 | -271.4531 | d33 | air | asphere |
| 34 | infinity | 2 | 1.5168 / 64.2 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | 1.5544E-05 | -3.5613E-08 | 0 |
| 18 | 0 | -2.0639E-05 | -9.4724E-09 | 0 |
| 26 | 0 | -3.1874E-05 | -3.7854E-09 | 7.1642E-11 |
| 33 | 0 | -2.1129E-07 | -3.1543E-08 | 1.1934E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Table 6 in text.md |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | lens table of Table 6 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | lens table of Table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
