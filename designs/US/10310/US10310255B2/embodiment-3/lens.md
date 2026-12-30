# Zoom lens, 13 elements, 15.45 to 72.8 mm, f/2.06 to 5.04

- lens: US10310255B2/embodiment-3
- source: US10310255B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.45 to 72.8
- f_number: 2.06 to 5.04
- half_field_deg: 35.79 to 10.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 5 aspheric surfaces. The focal length is 15.45 to 72.8
mm at f/2.06 to 5.04, with a half field of 35.79 to 10.63 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d17 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.45 | 2.06 | 35.79 | 1.2 | 27.45 | 3.05 | 7.19 | 5.26 | 3 |
| 2 | 34.76 | 4 | 21.45 | 10.04 | 8.9 | 9.4 | 6.24 | 2.29 | 12.24 |
| 3 | 72.8 | 5.04 | 10.63 | 30.01 | 0.33 | 11.55 | 8.86 | 2.16 | 19.27 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.484 | 1.2 | 1.92286 / 18.9 | element 1 |
| 2 | 45.367 | 4.7 | 1.7725 / 49.6 | element 2 |
| 3 | 574.85 | d3 | air |  |
| 4 | -1902.899 | 1 | 1.83481 / 42.7 | element 3 |
| 5 | 16.708 | 7.17 | air |  |
| 6 | -35.279 | 1 | 1.72916 / 54.7 | element 4 |
| 7 | 455.193 | 0.3 | air |  |
| 8 | 40.206 | 2.53 | 1.92286 / 18.9 | element 5 |
| 9 | 445.086 | d9 | air |  |
| 10 | 16.787 | 4.24 | 1.7433 / 49.3 | element 6, asphere |
| 11 | 281.262 | 0.5 | air | asphere |
| 12 | 13.02 | 3.54 | 1.48749 / 70.2 | element 7 |
| 13 | 33.472 | 0.8 | 1.84666 / 23.8 | element 8 |
| 14 | 10.658 | 1.69 | air |  |
| 15 | 36.72 | 2.17 | 1.55332 / 71.7 | element 9 |
| 16 | -44.038 | 1.2 | air | asphere |
| 17 | infinity | d17 | air | stop |
| 18 | 83.092 | 0.8 | 1.85135 / 40.1 | element 10, asphere |
| 19 | 18.854 | 1.02 | 1.80809 / 22.8 | element 11 |
| 20 | 28.055 | d20 | air |  |
| 21 | 37.666 | 3.73 | 1.6968 / 55.5 | element 12 |
| 22 | -41.799 | d22 | air |  |
| 23 | -38.919 | 1.3 | 1.85135 / 40.1 | element 13 |
| 24 | -734.572 | d24 | air | asphere |
| 25 | infinity | 1.03 | 1.51633 / 64.1 |  |
| 26 | infinity | 1.49 | air |  |
| 27 | infinity | 0.92 | 1.51633 / 64.1 |  |
| 28 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -5.45965E-06 | 7.87686E-09 | 2.87553E-10 | 0 |
| 11 | 0 | 2.17971E-05 | 1.91839E-08 | 0 | 0 |
| 16 | 0 | 1.86223E-05 | 9.60648E-09 | 5.82734E-09 | 0 |
| 18 | 0 | -7.38491E-06 | 2.81808E-07 | -2.65515E-09 | 0 |
| 24 | 0 | -8.11999E-06 | 5.23648E-08 | -4.49597E-10 | 1.7141E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.45 | mm | 0.0618 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 34.76 | mm | 0.139 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 72.8 | mm | 0.291 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
