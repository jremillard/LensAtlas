# Miniature camera lens, 5 elements, 3.697 mm

- lens: US12831098B2/example-3
- source: US12831098B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.697
- f_number: not given
- half_field_deg: 36.98
- wavelength_um: 0.55
- reading: program

## Description

A miniature camera lens by Changzhou AAC Raytech Optronics Co., Ltd. from the patent "Camera optical
lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.697 mm, with a half field
of 36.98 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.55 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 36.975 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.032 | 0.935 | 1.5444 / 55.82 | element 1, asphere |
| 2 | -1.512 | 0.043 | air | asphere |
| 3 | -7.07 | 0.288 | 1.67 / 19.39 | element 2, asphere |
| 4 | 3.646 | 0.202 | air | asphere |
| 5 | 271.561 | 0.434 | 1.5444 / 55.82 | element 3, asphere |
| 6 | -225.557 | 0.267 | air | asphere |
| 7 | -1.148 | 0.391 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -1.618 | 0.068 | air | asphere |
| 9 | 1.059 | 0.759 | 1.5346 / 55.69 | element 5, asphere |
| 10 | 1.073 | 0.9 | air | asphere |
| 11 | infinity | 0.11 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.661 | air | to the image |

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20.868 | -0.016526 | 0.16883 | -3.3932 | 28.585 | -149.58 | 487.64 | -953.36 |
| 2 | -6.9492 | 0.95198 | -9.2593 | 54.781 | -243.97 | 797.68 | -1831.3 | 2763.4 |
| 3 | -58.061 | 1.2581 | -10.822 | 69.354 | -357.85 | 1411.9 | -4050.9 | 8023 |
| 4 | -38.887 | 0.41964 | -3.0484 | 14.988 | -60.781 | 185.05 | -395.17 | 545.34 |
| 5 | 8.8422E+04 | 0.091118 | -3.0839 | 26.655 | -238.08 | 1724.3 | -9171.4 | 3.5052E+04 |
| 6 | 5.0747E+04 | 0.45172 | -4.1175 | 28.605 | -190.12 | 967.82 | -3576.1 | 9560.5 |
| 7 | -2.0957 | 1.2489 | -6.4023 | 37.77 | -197.36 | 765.41 | -2128.5 | 4244.3 |
| 8 | -2.2789 | -1.3688 | 13.22 | -90.972 | 449.51 | -1596 | 4101.1 | -7673.7 |
| 9 | -26.346 | 0.23294 | -2.5619 | 9.5936 | -25.156 | 48.058 | -67.037 | 68.31 |
| 10 | -6.0258 | -0.036572 | -0.22223 | 0.54321 | -0.7653 | 0.73758 | -0.50756 | 0.25339 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 1 | 1016.5 | -452.9 | 0 | 0 | 0 | 0 | 0 |
| 2 | -2440.1 | 949.5 | 0 | 0 | 0 | 0 | 0 |
| 3 | -1.0279E+04 | 7624 | -2481.1 | 0 | 0 | 0 | 0 |
| 4 | -425.65 | 140.68 | -0.23088 | 0 | 0 | 0 | 0 |
| 5 | -9.5993E+04 | 1.8779E+05 | -2.5942E+05 | 2.4665E+05 | -1.5342E+05 | 5.6202E+04 | -9200.1 |
| 6 | -1.8608E+04 | 2.64E+04 | -2.7032E+04 | 1.9467E+04 | -9359.2 | 2698 | -352.7 |
| 7 | -6084.3 | 6205.6 | -4334.8 | 1882.4 | -372.36 | -34.874 | 22.077 |
| 8 | 1.0483E+04 | -1.0421E+04 | 7444.1 | -3718.8 | 1232.5 | -243.35 | 21.651 |
| 9 | -50.822 | 27.472 | -10.647 | 2.8779 | -0.51469 | 0.054718 | -0.0026318 |
| 10 | -0.092282 | 0.02445 | -0.0046534 | 6.1903E-04 | -5.4586E-05 | 2.8651E-06 | -6.7866E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.697 | mm | 0.0148 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- K is used as printed. The formula of the patent has (1 + K), so it is the usual conic constant.
