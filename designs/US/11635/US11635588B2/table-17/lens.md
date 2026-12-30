# Camera lens, 6 elements, 4.58 mm, f/1.82

- lens: US11635588B2/table-17
- source: US11635588B2
- example: Table 17, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.58
- f_number: 1.82
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.58 mm at f/1.82, with a half field
of 40.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5748 | air | 0 in the patent, stop |
| 2 | 1.5979 | 0.8123 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 5.1427 | 0.1274 | air | 2 in the patent, asphere |
| 4 | 21.005 | 0.25 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 6.9885 | 0.2521 | air | 4 in the patent, asphere |
| 6 | 21.055 | 0.2954 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 20.1726 | 0.1584 | air | 6 in the patent, asphere |
| 8 | 2229.6734 | 0.325 | 1.65 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 500 | 0.4308 | air | 8 in the patent, asphere |
| 10 | 14.5906 | 0.61 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 27.5815 | 0.1212 | air | 10 in the patent, asphere |
| 12 | 3.2256 | 0.7981 | 1.64 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.8851 | 0.4584 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.4537 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0081 | -0.006839 | 0.044165 | -0.1318 | 0.23539 | -0.24437 | 0.13693 | -0.030898 | -0.0035311 | 0.0018341 |
| 3 | 0 | -0.035325 | 0.032959 | -0.21053 | 0.67321 | -1.2742 | 1.4737 | -1.0261 | 0.39461 | -0.06431 |
| 4 | 87.7022 | -0.056147 | 0.090454 | -0.32716 | 1.2115 | -2.593 | 3.3472 | -2.577 | 1.092 | -0.19531 |
| 5 | 4.4979 | -0.01214 | 0.0072404 | 0.32214 | -1.3103 | 3.4634 | -5.7319 | 5.7832 | -3.2537 | 0.79428 |
| 6 | 23.1275 | -0.027573 | -0.26586 | 1.4565 | -5.3383 | 12.01 | -17.025 | 14.812 | -7.241 | 1.5306 |
| 7 | -93.1433 | -0.069801 | 0.093246 | -0.33473 | 0.61622 | -0.79009 | 0.59858 | -0.21586 | 0.0016446 | 0.016544 |
| 8 | 99 | -0.10333 | 0.011898 | -0.063224 | 0.45826 | -1.0856 | 1.3304 | -0.92492 | 0.34572 | -0.054563 |
| 9 | 99 | -0.058911 | -0.15748 | 0.41682 | -0.5881 | 0.55243 | -0.32494 | 0.11232 | -0.020748 | 0.0015731 |
| 10 | 8.7211 | 0.069212 | -0.12918 | 0.024705 | 0.075373 | -0.094579 | 0.054841 | -0.017415 | 0.0028988 | -0.00019738 |
| 11 | 24.492 | 0.10572 | -0.13292 | 0.071676 | -0.023914 | 0.0046845 | -0.0003862 | -2.7858e-05 | 7.9572e-06 | -4.4033e-07 |
| 12 | -0.7535 | -0.12164 | 0.013091 | 0.0049207 | -0.0019515 | 0.00035461 | -4.1242e-05 | 3.1422e-06 | -1.415e-07 | 2.8139e-09 |
| 13 | -0.9935 | -0.16407 | 0.074089 | -0.031472 | 0.0095882 | -0.0019407 | 0.00025255 | -2.0195e-05 | 9.0125e-07 | -1.7186e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.58 | mm | 0.0183 | printed | lens table of Table 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
