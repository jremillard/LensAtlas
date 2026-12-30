# Miniature camera lens, 6 elements, 4.078 mm, f/2.04

- lens: US10025074B2/example-2
- source: US10025074B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.078
- f_number: 2.04
- half_field_deg: 42.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SONY CORPORATION from the patent "Imaging lens and imaging unit". It has
6 elements and 12 aspheric surfaces. The focal length is 4.078 mm at f/2.04, with a half field of
42.28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.28 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.29 | air |  |
| 2 | infinity | -0.29 | air | stop |
| 3 | 1.6864 | 0.5825 | 1.543 / 56 | element 1, asphere |
| 4 | 7.5554 | 0.0353 | air | asphere |
| 5 | 7.4324 | 0.217 | 1.65 / 21.5 | element 2, asphere |
| 6 | 3.2125 | 0.3001 | air | asphere |
| 7 | 5.5 | 0.4 | 1.543 / 56 | element 3, asphere |
| 8 | 9 | 0.1934 | air | asphere |
| 9 | 11.0182 | 0.3497 | 1.635 / 23.9 | element 4, asphere |
| 10 | 5.4753 | 0.3734 | air | asphere |
| 11 | 19.4337 | 0.75 | 1.534 / 55.64 | element 5, asphere |
| 12 | -2.6309 | 0.444 | air | asphere |
| 13 | 2.1983 | 0.5 | 1.534 / 55.64 | element 6, asphere |
| 14 | 1.032 | 0.6536 | air | asphere |
| 15 | infinity | 0.11 | 1.514 / 51.4 |  |
| 16 | infinity | 0.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.1862 | 0 | -4.47104E-03 | 0 | 3.9693E-03 | 0 | -2.42993E-02 | 0 |
| 4 | 10 | 0 | -3.6786E-02 | 0 | 1.70733E-02 | 0 | 1.18524E-03 | 0 |
| 5 | -10 | 0 | -2.64303E-02 | 0 | 6.22339E-02 | 0 | -3.17679E-02 | 0 |
| 6 | -20 | 0 | 6.336E-02 | 0 | 1.21291E-01 | 0 | -6.50193E-01 | 0 |
| 7 | -10 | 0 | -2.47859E-02 | 0 | -4.22195E-02 | 0 | -9.77448E-05 | 0 |
| 8 | 10 | 0 | -6.90463E-02 | 0 | -3.66563E-04 | 0 | 4.8631E-02 | 0 |
| 9 | -10 | -1.13719E-02 | -1.15355E-01 | -2.31897E-01 | 3.18747E-01 | 5.68636E-02 | -1.384E-01 | -7.432E-02 |
| 10 | 4.6949 | 2.49178E-02 | -2.45427E-01 | 6.81291E-02 | 4.83286E-02 | 1.98696E-02 | -2.23271E-02 | -4.29297E-03 |
| 11 | 9.8225 | -3.31438E-02 | 5.66494E-02 | -1.32709E-01 | 2.45388E-02 | 2.96795E-02 | 3.41498E-03 | -1.16784E-02 |
| 12 | -10 | -8.95595E-02 | 1.25414E-03 | 3.63944E-03 | -2.78459E-02 | 9.16563E-03 | 1.07219E-02 | -1.3002E-03 |
| 13 | -0.587987207 | -8.87534E-02 | -3.67667E-01 | 1.58346E-01 | 3.54229E-02 | -5.21647E-03 | -1.14088E-02 | 4.78819E-04 |
| 14 | -4.154770973 | -1.45184E-02 | -1.79081E-01 | 1.04474E-01 | 2.65325E-02 | -3.84963E-02 | 8.44647E-03 | 2.23799E-04 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.2288E-02 | 0 | -1.40306E-04 | 0 | -9.9283E-03 | 0 | 0 |
| 4 | -3.10544E-02 | 0 | 1.21655E-02 | 0 | -5.9624E-03 | 0 | 0 |
| 5 | 9.39899E-02 | 0 | -1.41545E-01 | 0 | 1.01735E-01 | 0 | -2.90403E-02 |
| 6 | 1.87261E+00 | 0 | -2.73398E+00 | 0 | 2.05419E+00 | 0 | -6.13763E-01 |
| 7 | 4.17555E-02 | 0 | -1.11968E-01 | 0 | 7.88884E-02 | 0 | -5.66499E-03 |
| 8 | -1.40687E-01 | 0 | 7.57128E-02 | 0 | 9.70642E-03 | 0 | -1.00559E-02 |
| 9 | 1.51581E-02 | 4.4346E-02 | 7.10352E-03 | 1.12871E-03 | 1.06492E-05 | -1.48635E-02 | -7.65909E-03 |
| 10 | -1.0435E-02 | 2.34532E-03 | 4.90411E-04 | 1.17633E-03 | 4.12482E-03 | 1.43481E-03 | -4.67111E-04 |
| 11 | -2.41092E-03 | 3.2169E-03 | -2.14622E-03 | 1.6747E-03 | -1.21865E-03 | 5.94192E-04 | 2.37831E-04 |
| 12 | -2.35417E-03 | -3.99661E-04 | -4.29781E-05 | 3.48817E-04 | 8.09967E-05 | -5.35468E-05 | -4.42238E-06 |
| 13 | 1.29286E-03 | 2.43831E-05 | -1.10965E-04 | 1.65483E-06 | 5.45784E-06 | -6.57427E-07 | 1.12769E-08 |
| 14 | 2.28382E-04 | 5.15144E-05 | -1.18969E-04 | -2.87487E-06 | 1.23073E-05 | -3.62891E-07 | -3.81498E-07 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 9.28444E-03 | 1.14224E-02 | 5.46667E-03 | -1.08552E-02 |
| 10 | -1.20397E-03 | -8.79235E-04 | -4.14674E-05 | 3.86562E-04 |
| 11 | -6.8648E-05 | -1.63554E-04 | -1.3743E-05 | 4.36753E-05 |
| 12 | 6.25376E-07 | 4.81564E-07 | -3.47317E-07 | -1.77522E-07 |
| 13 | 8.42301E-10 | -1.38127E-09 | -1.58601E-10 | 9.74522E-11 |
| 14 | -5.32011E-09 | -5.68845E-11 | 4.81453E-10 | 2.72376E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.078 | mm | 0.0163 | printed | lens table of Example 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -8.879 | mm | 0.071 | printed | lens table of Example 2 in text.md |
| f_element4 | focal length of element 4 in air |  | -17.572 | mm | 0.141 | printed | lens table of Example 2 in text.md |
| f_element6 | focal length of element 6 in air |  | -4.281 | mm | 0.0342 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The stop was added in the second check from the text of the patent. The table marks surface 2 as
  the stop (STO).
