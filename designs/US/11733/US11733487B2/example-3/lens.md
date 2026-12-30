# Miniature camera lens, 6 elements, 5.49 mm, f/1.85

- lens: US11733487B2/example-3
- source: US11733487B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.49
- f_number: 1.85
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.49 mm at f/1.85, with a
half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.717 | air | 0 in the patent, stop |
| 2 | 1.9283 | 0.9124 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 9.4154 | 0.1542 | air | 2 in the patent, asphere |
| 4 | -17.7444 | 0.3368 | 1.67 / 19.2 | 3 in the patent, element 2, asphere |
| 5 | 14.35 | 0.43 | air | 4 in the patent, asphere |
| 6 | -147.215 | 0.2933 | 1.62 / 26 | 5 in the patent, element 3, asphere |
| 7 | 15.833 | 0.1542 | air | 6 in the patent, asphere |
| 8 | 12.2831 | 0.32 | 1.67 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | 24.1572 | 0.6146 | air | 8 in the patent, asphere |
| 10 | 11.7104 | 0.5403 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -4.6923 | 0.7069 | air | 10 in the patent, asphere |
| 12 | 14.5783 | 0.5 | 1.54 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | 1.7358 | 0.7042 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.2235 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.4202 | -0.0071266 | 0.0054169 | -0.021395 | 0.041387 | -0.053293 | 0.043453 | -0.021727 | 0.0060444 | -0.00072347 |
| 3 | -27.9565 | -0.0057888 | 0.018303 | -0.060324 | 0.12914 | -0.16524 | 0.12763 | -0.058628 | 0.014695 | -0.0015424 |
| 4 | 0 | -0.00044676 | 0.027343 | -0.058195 | 0.12085 | -0.16391 | 0.13575 | -0.066425 | 0.017614 | -0.0019292 |
| 5 | 3.9026 | 0.014719 | 0.0074621 | 0.084759 | -0.34818 | 0.73571 | -0.90367 | 0.64831 | -0.25177 | 0.041051 |
| 6 | -60.589 | -0.08139 | 0.14393 | -0.58238 | 1.4194 | -2.2174 | 2.1584 | -1.266 | 0.40741 | -0.054816 |
| 7 | 14.6488 | -0.10949 | 0.0566 | 0.066144 | -0.3676 | 0.62685 | -0.60627 | 0.34579 | -0.10777 | 0.014217 |
| 8 | -98.3271 | -0.13199 | 0.068469 | 0.014348 | -0.085944 | 0.098705 | -0.074308 | 0.038118 | -0.011241 | 0.0013826 |
| 9 | 71.911 | -0.10695 | 0.04837 | -0.021864 | 0.020757 | -0.023286 | 0.015934 | -0.005891 | 0.0011013 | -8.196e-05 |
| 10 | -87.6913 | -0.012933 | -0.02611 | 0.025522 | -0.014709 | 0.0054561 | -0.0013621 | 0.00021903 | -1.9861e-05 | 7.564e-07 |
| 11 | -38.73 | -0.053344 | 0.019523 | -0.0065036 | 0.0041093 | -0.0019656 | 0.00052045 | -7.5893e-05 | 5.7605e-06 | -1.78e-07 |
| 12 | -22.7427 | -0.2469 | 0.12152 | -0.034678 | 0.0066223 | -0.00086021 | 7.4709e-05 | -4.1449e-06 | 1.3277e-07 | -1.8685e-09 |
| 13 | -9.6019 | -0.096744 | 0.039917 | -0.010463 | 0.0018208 | -0.00021459 | 1.6705e-05 | -8.1636e-07 | 2.2736e-08 | -2.7687e-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.49 | mm | 0.15 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.358 mm and the patent prints 5.49. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
