# Miniature camera lens, 6 elements, 3.809 mm, f/2.4

- lens: US11726301B2/table-4
- source: US11726301B2
- example: Table 4, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.809
- f_number: 2.4
- half_field_deg: 38.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Lens assembly and
electronic device including the same". It has 6 elements and 12 aspheric surfaces. The focal length
is 3.809 mm at f/2.4, with a half field of 38.29 degrees.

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
- Half field: 38.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.725847 | air | stop |
| 2 | 1.343954 | 0.500125 | 1.5441 / 60 | 1 in the patent, element 1, asphere |
| 3 | 6.56092 | 0.089914 | air | 2 in the patent, asphere |
| 4 | -350.037 | 0.220001 | 1.6737 / 20 | 3 in the patent, element 2, asphere |
| 5 | 5.26116 | 0.218608 | air | 4 in the patent, asphere |
| 6 | 5.232203 | 0.220404 | 1.5348 / 55.71 | 5 in the patent, element 3, asphere |
| 7 | 3.785773 | 0.163998 | air | 6 in the patent, asphere |
| 8 | 3.17023 | 0.220364 | 1.67266 / 19.2 | 7 in the patent, element 4, asphere |
| 9 | 2.967296 | 0.38286 | air | 8 in the patent, asphere |
| 10 | 6.553577 | 0.31518 | 1.53544 / 55.7 | 9 in the patent, element 5, asphere |
| 11 | -4.03722 | 0.826781 | air | 10 in the patent, asphere |
| 12 | 12.70509 | 0.27918 | 1.5441 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.431747 | 0.163917 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.2 | 13 in the patent |
| 15 | infinity | 0.438116 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.320323 | -0.03111 | 0.055353 | -0.6975 | 3.724033 | -13.3603 | 28.84932 | -37.0732 | 25.96609 | -7.80333 |
| 3 | -69.4507 | -0.06618 | 0.182296 | -2.22205 | 13.02542 | -46.6092 | 101.4589 | -130.479 | 90.32053 | -25.9044 |
| 4 | 160185.3 | -0.02321 | 0.24574 | -1.94097 | 12.0113 | -42.0446 | 88.59152 | -109.448 | 72.47986 | -19.7844 |
| 5 | 3.581506 | 0.027784 | 0.378442 | -2.8432 | 16.89755 | -60.1169 | 134.2185 | -182.999 | 140.2789 | -46.3259 |
| 6 | 0 | -0.14526 | 0.157149 | -1.52693 | 7.562953 | -28.2144 | 70.64378 | -107.493 | 88.80859 | -29.966 |
| 7 | -0.9717 | -0.14516 | -0.46842 | 6.144409 | -32.734 | 94.66313 | -163.508 | 169.0924 | -97.1243 | 24.04349 |
| 8 | -8.01525 | -0.31106 | -0.12306 | 3.90122 | -16.8096 | 36.82877 | -47.491 | 36.30361 | -15.2778 | 2.744677 |
| 9 | 0 | -0.36125 | 0.042896 | 1.810018 | -6.8147 | 12.59725 | -13.6012 | 8.710677 | -3.0499 | 0.447105 |
| 10 | 0 | -0.00724 | -0.45039 | 1.40306 | -2.47258 | 2.532067 | -1.65723 | 0.688279 | -0.16129 | 0.015836 |
| 11 | -2.67065 | 0.098891 | -0.35016 | 0.936587 | -1.35167 | 1.071306 | -0.49419 | 0.133341 | -0.0196 | 0.00121 |
| 12 | -25.2234 | -0.47114 | 0.436892 | -0.23837 | 0.085477 | -0.02041 | 0.003205 | -0.00032 | 1.81e-05 | -4.49e-07 |
| 13 | -10.7709 | -0.20812 | 0.150863 | -0.07708 | 0.027984 | -0.00734 | 0.001348 | -0.000163 | 1.14e-05 | -3.51e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.809 | mm | 0.0152 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop is a row of its own in front of the lens in the patent, 0.725847 behind the vertex of the
  first lens surface. It is surface 1 here, so every lens surface has a number that is higher by one
  than in the patent.
