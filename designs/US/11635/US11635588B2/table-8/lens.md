# Camera lens, 6 elements, 4.52 mm, f/1.79

- lens: US11635588B2/table-8
- source: US11635588B2
- example: Table 8, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.52
- f_number: 1.79
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.52 mm at f/1.79, with a half field
of 40.6 degrees.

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
- Half field: 40.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5767 | air | 0 in the patent, stop |
| 2 | 1.608 | 0.8165 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 5.1954 | 0.1291 | air | 2 in the patent, asphere |
| 4 | 25.5033 | 0.2573 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 7.4632 | 0.2554 | air | 4 in the patent, asphere |
| 6 | 200 | 0.3167 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -34.6368 | 0.1381 | air | 6 in the patent, asphere |
| 8 | -88.9217 | 0.2566 | 1.65 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 2000 | 0.4795 | air | 8 in the patent, asphere |
| 10 | 11.7846 | 0.6686 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 22.2771 | 0.1652 | air | 10 in the patent, asphere |
| 12 | 3.4832 | 0.7439 | 1.64 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.8002 | 0.2676 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.5611 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.0033 | -0.0053141 | 0.03575 | -0.10141 | 0.16983 | -0.15802 | 0.06757 | 0.0019332 | -0.011805 | 0.0026811 |
| 3 | -0.1324 | -0.033751 | 0.017731 | -0.13556 | 0.44615 | -0.85901 | 1.0174 | -0.7317 | 0.29219 | -0.049571 |
| 4 | 99 | -0.056172 | 0.082455 | -0.30313 | 1.1473 | -2.4451 | 3.1333 | -2.4035 | 1.0197 | -0.18355 |
| 5 | 1.123 | -0.013287 | 0.025433 | 0.18836 | -0.82043 | 2.382 | -4.2212 | 4.4757 | -2.6193 | 0.66326 |
| 6 | 99 | -0.024711 | -0.20953 | 1.2854 | -5.3371 | 13.286 | -20.521 | 19.246 | -10.054 | 2.2518 |
| 7 | 99 | -0.0099644 | -0.26318 | 1.1059 | -3.1512 | 5.5931 | -6.3996 | 4.5922 | -1.8797 | 0.33581 |
| 8 | -99 | -0.060578 | -0.25827 | 0.79275 | -1.4228 | 1.6525 | -1.2773 | 0.65097 | -0.20115 | 0.027587 |
| 9 | -99 | -0.035338 | -0.27598 | 0.70382 | -1.0275 | 0.96144 | -0.55043 | 0.18247 | -0.031635 | 0.0021575 |
| 10 | -57.3277 | 0.057623 | -0.086378 | -0.036228 | 0.13345 | -0.12872 | 0.065985 | -0.019138 | 0.0029545 | -0.00018849 |
| 11 | -38.1782 | 0.095539 | -0.11721 | 0.06152 | -0.019687 | 0.0034752 | -0.00017947 | -4.3103e-05 | 7.6903e-06 | -3.7238e-07 |
| 12 | -0.7343 | -0.12002 | 0.011617 | 0.0049595 | -0.0017599 | 0.00028856 | -3.0372e-05 | 2.1448e-06 | -9.2635e-08 | 1.8182e-09 |
| 13 | -1.0102 | -0.16993 | 0.075095 | -0.030506 | 0.0086818 | -0.0016089 | 0.00018945 | -1.3626e-05 | 5.4588e-07 | -9.3549e-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52 | mm | 0.0181 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
