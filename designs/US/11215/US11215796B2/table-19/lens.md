# Miniature camera lens, 5 elements, 3.76 mm

- lens: US11215796B2/table-19
- source: US11215796B2
- example: Table 19, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Optical imaging lens
assembly comprising five lenses of +−++− refractive powers". It has 5 elements and 10 aspheric
surfaces. The focal length is 3.76 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.305 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4497 | 0.5629 | 1.5 / 81.6 | element 1, asphere |
| 2 | 9.3699 | 0.2096 | air | asphere |
| 3 | -18.7156 | 0.21 | 1.82 / 24.1 | element 2, asphere |
| 4 | 8.9542 | 0.3181 | air | asphere |
| 5 | -106.0898 | 0.5246 | 1.54 / 56.1 | element 3, asphere |
| 6 | -5.842 | 0.5693 | air | asphere |
| 7 | -500 | 0.6171 | 1.54 / 56.1 | element 4, asphere |
| 8 | -2.876 | 0.6 | air | asphere |
| 9 | 2.7142 | 0.21 | 1.54 / 55.7 | element 5, asphere |
| 10 | 0.8804 | 0.35 | air | asphere |
| 11 | infinity | 0.11 | 1.52 / 64.2 |  |
| 12 | infinity | 0.2184 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1395 | 1.2102E-02 | 3.9315E-01 | -3.6667E-02 | -2.0804E+00 | 6.6892E+00 | -1.3121E+01 | 1.5306E+01 |
| 2 | 45.977 | -2.7793E-02 | 6.9367E-01 | -5.7954E-02 | -3.9192E+00 | 1.3178E+01 | -2.7278E+01 | 3.3797E+01 |
| 3 | -100 | -5.1598E-02 | 1.861E-01 | 9.0695E-02 | -8.408E-01 | 1.495E+00 | -1.2807E+00 | 4.4588E-01 |
| 4 | 87.9022 | -4.9963E-02 | -2.2407E-01 | 1.6293E-01 | 6.1297E-01 | -1.2593E+00 | 1.3806E+00 | -5.364E-01 |
| 5 | -100 | -1.4258E-01 | -6.386E-01 | 6.1816E-02 | 3.1967E+00 | -1.021E+01 | 1.9723E+01 | -2.2568E+01 |
| 6 | 22.7623 | -1.0283E-01 | 1.2947E-01 | -3.1271E-02 | -5.476E-01 | 1.3757E+00 | -2.1127E+00 | 1.9417E+00 |
| 7 | 98 | -5.7902E-02 | -6.0536E-03 | -4.5163E-02 | -1.9995E-02 | 7.95E-02 | -1.1559E-01 | 8.8836E-02 |
| 8 | -1.1689 | -9.6767E-03 | -1.697E-01 | 2.6784E-02 | 2.5786E-01 | -2.2869E-01 | 1.2635E-01 | -4.0954E-02 |
| 9 | -100 | -6.3104E-01 | -6.2813E-01 | 6.9131E-01 | 4.2856E-01 | -1.953E-01 | 5.6985E-02 | -1.0203E-02 |
| 10 | -8.4436 | -2.218E-01 | -1.2725E-01 | 1.9965E-01 | 5.5922E-02 | -1.6491E-02 | 3.176E-03 | -3.828E-04 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -9.7435E+00 | 2.5994E+00 |
| 2 | -2.2932E+01 | 6.5363E+00 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 1.3937E+01 | -3.4699E+00 |
| 6 | -9.8376E-01 | 2.1432E-01 |
| 7 | -3.3284E-02 | 4.7711E-03 |
| 8 | 7.0468E-03 | -4.9604E-04 |
| 9 | 1.0203E-03 | -4.3632E-05 |
| 10 | 2.6205E-05 | -7.7669E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | lens table of Table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
