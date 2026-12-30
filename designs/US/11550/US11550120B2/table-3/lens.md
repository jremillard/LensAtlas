# Miniature camera lens, 4 elements, 0.9994 mm, f/2.0414

- lens: US11550120B2/table-3
- source: US11550120B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.9994
- f_number: 2.0414
- half_field_deg: 38.8126
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 4 elements and 6 aspheric surfaces. The focal length is 0.9994 mm at
f/2.0414, with a half field of 38.8126 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number 2.0414 (focal length divided by entrance pupil diameter).
- Half field: 38.8126 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 0.727726867 | 0.219 | 1.535 / 55.688 | element 1, asphere |
| 3 | -4.260379542 | -0.01 | air | asphere |
| 4 | infinity | 0.174 | air |  |
| 5 | -0.424865845 | 0.281 | 1.535 / 55.688 | element 2, asphere |
| 6 | -0.215521363 | 0.018 | air | asphere |
| 7 | 2.013813486 | 0.145 | 1.671 / 19.233 | element 3, asphere |
| 8 | 0.354866619 | 0.091 | air | asphere |
| 9 | infinity | 0.145 | 1.517 / 64.137 | element 4 |
| 10 | infinity | 0.382 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -1.800681 | 2.677063E-01 | -1.3175E+02 | 8.239498E+03 | -2.491739E+05 | 3.810196E+06 | -2.855733E+07 | 8.30372E+07 | 0 | 0 |
| 3 | -699.2924 | -5.396646E+00 | 1.812408E+02 | -7.428431E+03 | 2.56114E+05 | -6.429725E+06 | 9.096302E+07 | -5.167201E+08 | 0 | 0 |
| 5 | -14.03136 | -1.866688E+01 | 1.555455E+02 | 6.331536E+03 | -3.44362E+05 | 7.038025E+06 | -5.829145E+07 | 7.899108E+06 | 2.342135E+09 | -7.817283E+09 |
| 6 | -4.65657 | -2.070022E+01 | 4.621414E+02 | -7.915026E+03 | 8.611598E+04 | -5.683536E+05 | 2.295657E+06 | -5.219291E+06 | 3.996043E+06 | 1.008407E+07 |
| 7 | -226.0879 | -2.031115E+00 | 4.529216E+00 | -1.562223E+02 | 8.160027E+02 | 3.96491E+02 | 6.281934E+03 | -6.812604E+03 | -1.77687E+06 | 7.235509E+06 |
| 8 | -9.700554 | -4.405551E+00 | 3.366285E+01 | -2.41442E+02 | 1.04274E+03 | -2.332303E+03 | 1.883332E+03 | -1.935801E+03 | 1.072431E+04 | -1.123293E+04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.9994 | mm | 0.004 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
