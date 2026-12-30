# Miniature camera lens, 7 elements, 1.04 mm, f/2.08

- lens: US11092787B2/table-9
- source: US11092787B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.04
- f_number: 2.08
- half_field_deg: 97.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus having the same". It has 7 elements and 12 aspheric surfaces. The focal length
is 1.04 mm at f/2.08, with a half field of 97.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number 2.08 (focal length divided by entrance pupil diameter).
- Half field: 97.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.335 | 1 | 1.72916 / 54.7 | element 1 |
| 2 | 2.991 | 1.8 | air |  |
| 3 | 73.552 | 0.89 | 1.54410 / 56.1 | element 2, asphere |
| 4 | 1.838 | 1.19 | air | asphere |
| 5 | 13.946 | 1.1 | 1.82943 / 37.0 | element 3, asphere |
| 6 | -3.873 | 0.59 | air | asphere |
| 7 | infinity | 0.04 | air | stop |
| 8 | 2.825 | 0.79 | 1.54410 / 56.1 | element 4, asphere |
| 9 | -1.458 | 0.11 | air | asphere |
| 10 | -1.444 | 0.4 | 1.65100 / 21.5 | element 5, asphere |
| 11 | 10.455 | 0.05 | air | asphere |
| 12 | 2.316 | 0.77 | 1.54410 / 56.1 | element 6, asphere |
| 13 | -3.510 | 0.19 | air | asphere |
| 14 | 1.564 | 0.45 | 1.65100 / 21.5 | element 7, asphere |
| 15 | 1.180 | 0.47 | air | asphere |
| 16 | infinity | 0.11 | 1.51680 / 64.2 | filter or cover glass |
| 17 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -50 | 3.249369E-02 | -1.263553E-02 | 1.981376E-03 | -1.663552E-04 | 7.43026E-06 | -1.381872E-07 |
| 4 | -0.904473 | 5.997618E-02 | -1.795088E-02 | -9.265896E-03 | 5.14145E-03 | -8.874027E-04 | 5.267881E-05 |
| 5 | -7.090288 | -9.977766E-03 | 1.316325E-03 | 0 | 0 | 0 | 0 |
| 6 | -2.256187 | 2.827595E-03 | -2.297607E-04 | 0 | 0 | 0 | 0 |
| 8 | -6.622161 | -2.23752E-02 | -3.224951E-01 | 7.20616E-01 | -1.776174E+00 | 0 | 0 |
| 9 | 1.555284 | -2.90745E-01 | 7.435095E-01 | -1.124138E+00 | 5.715935E-01 | 0 | 0 |
| 10 | -1.822471 | -3.00284E-01 | 1.236175E+00 | -2.125112E+00 | 1.313629E+00 | 0 | 0 |
| 11 | 98.782576 | -8.402233E-02 | 4.097405E-01 | -4.63609E-01 | 2.164448E-01 | -4.176504E-02 | 0 |
| 12 | -4.605857 | -4.677306E-02 | -1.409829E-05 | 4.56558E-02 | -2.528014E-02 | 3.828829E-03 | 0 |
| 13 | -49.920795 | -2.487804E-01 | 3.420216E-01 | -3.816275E-01 | 2.506305E-01 | -5.483105E-02 | 0 |
| 14 | -10 | -1.85019E-01 | -1.701399E-01 | 1.842324E-01 | -4.289218E-02 | -3.574786E-04 | 1.470332E-04 |
| 15 | -2.214673 | -2.782233E-01 | 1.267887E-01 | -3.885883E-02 | 8.565027E-03 | -8.996769E-04 | -4.635731E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.04 | mm | 0.00859 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
