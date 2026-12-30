# Miniature camera lens, 6 elements, 4.76 mm, f/1.6

- lens: US11914112B2/example-4
- source: US11914112B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 1.6
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 14 aspheric surfaces. The focal length is 4.76 mm at f/1.6, with a half field of 39.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.6 (focal length divided by entrance pupil diameter).
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3802 | air | stop |
| 2 | 2.0000 | 0.5126 | 1.544 / 55.86 | element 1, asphere |
| 3 | 2.9904 | 0.115 | air | asphere |
| 4 | 2.8617 | 0.6318 | 1.544 / 55.86 | element 2, asphere |
| 5 | 30.8696 | 0.03 | air | asphere |
| 6 | 18.5156 | 0.22 | 1.671 / 19.48 | element 3, asphere |
| 7 | 4.3394 | 0.4403 | air | asphere |
| 8 | 4.8506 | 0.2813 | 1.671 / 19.48 | element 4, asphere |
| 9 | 6.0814 | 0.5173 | air | asphere |
| 10 | -6.1750 | 0.5065 | 1.535 / 55.66 | element 5, asphere |
| 11 | -2.2018 | 0.0314 | air | asphere |
| 12 | infinity | 0.4445 | 1.671 / 19.48 | filter or cover glass, asphere |
| 13 | infinity | 0.1848 | air | asphere |
| 14 | 8.2157 | 0.4875 | 1.535 / 55.66 | element 6, asphere |
| 15 | 1.6007 | 0.3 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 17 | infinity | 0.6931 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.976655 | -1.192969E-02 | 3.865475E-02 | -1.195738E-01 | 1.766653E-01 | -1.576929E-01 | 7.981613E-02 | -2.101411E-02 | 2.241676E-03 |
| 3 | -19.35882 | 1.855313E-02 | -1.117583E-01 | 1.265626E-01 | -9.62734E-02 | 5.292456E-02 | -1.761668E-02 | 2.972028E-03 | -1.911757E-04 |
| 4 | -11.2366 | 6.420155E-03 | -8.335213E-02 | 1.49171E-01 | -1.763402E-01 | 1.66129E-01 | -9.59347E-02 | 2.935732E-02 | -3.724897E-03 |
| 5 | 0 | -1.310087E-01 | 2.720859E-01 | -3.180566E-01 | 2.14492E-01 | -1.029006E-01 | 4.324201E-02 | -1.331421E-02 | 1.804316E-03 |
| 6 | 0 | -1.12578E-01 | 2.994328E-01 | -3.353825E-01 | 1.909099E-01 | -7.522507E-02 | 3.914649E-02 | -1.697107E-02 | 2.943707E-03 |
| 7 | 0.9708958 | -2.887413E-02 | 1.493992E-01 | -2.873687E-01 | 4.406111E-01 | -4.926013E-01 | 3.546457E-01 | -1.407541E-01 | 2.369863E-02 |
| 8 | -0.5845881 | -1.00857E-01 | 1.122993E-01 | -3.018365E-01 | 4.373752E-01 | -3.569546E-01 | 1.514429E-01 | -2.545006E-02 | 0 |
| 9 | -0.1723744 | -9.305235E-02 | 1.140507E-01 | -2.756126E-01 | 3.332573E-01 | -2.25102E-01 | 7.967676E-02 | -1.118958E-02 | 0 |
| 10 | 3.394546 | -1.430694E-02 | 9.042992E-02 | -1.148358E-01 | 5.712912E-02 | -1.409223E-02 | 1.417493E-03 | 1.25743E-05 | 0 |
| 11 | -5.484798 | -1.001347E-02 | 6.967656E-02 | -1.090545E-01 | 7.076642E-02 | -2.268863E-02 | 3.561679E-03 | -2.199E-04 | 0 |
| 12 | 0 | 7.466269E-02 | -7.903925E-02 | -1.380549E-02 | 3.162618E-02 | -1.289857E-02 | 2.259601E-03 | -1.484958E-04 | 0 |
| 13 | 0 | 7.868812E-02 | -1.133632E-01 | 5.093735E-02 | -1.167611E-02 | 1.354466E-03 | -6.231025E-05 | 0 | 0 |
| 14 | 3.952089 | -2.149192E-01 | 9.596561E-02 | -2.306028E-02 | 3.380942E-03 | -3.010188E-04 | 1.500206E-05 | -3.237248E-07 | 0 |
| 15 | -8.449574 | -1.114224E-01 | 5.380307E-02 | -1.558395E-02 | 2.715695E-03 | -2.846377E-04 | 1.649876E-05 | -4.0288E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.1 deg | 3.93 | mm | 0.0393 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19.
