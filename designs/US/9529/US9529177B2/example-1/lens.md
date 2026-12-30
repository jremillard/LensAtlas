# Miniature camera lens, 5 elements, 3.98 mm, f/2.39

- lens: US9529177B2/example-1
- source: US9529177B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.98
- f_number: 2.39
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.98 mm at f/2.39, with a half field of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.39 (focal length divided by entrance pupil diameter).
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0803 | air | stop |
| 2 | 2.0328 | 0.6818 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -2.8652 | 0.1 | air | asphere |
| 4 | -5.2661 | 0.25 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 6.4100 | 0.6756 | air | asphere |
| 6 | -0.9842 | 0.3638 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -0.7266 | 0.1006 | air | asphere |
| 8 | -11.5366 | 0.5048 | 1.63351 / 23.63 | element 4, asphere |
| 9 | 11.2855 | 0.326 | air | asphere |
| 10 | -3.7727 | 0.5442 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 5.5198 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.51680 / 64.20 | filter or cover glass |
| 13 | infinity | 0.4586 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.4062608 | 6.6845892E-02 | -1.1672219E+00 | 3.2751738E+00 | 3.0280456E+00 | -4.2748299E+01 | 1.1408478E+02 | -1.4876682E+02 | 9.8427775E+01 | -2.6523462E+01 |
| 3 | -13.264623 | -1.1906717E-01 | 2.010233E-01 | -2.7279787E+00 | 1.2856991E+01 | -3.4076281E+01 | 5.3351305E+01 | -4.9061931E+01 | 2.4677476E+01 | -5.3082036E+00 |
| 4 | 15.018909 | -2.8548716E-02 | 1.3837409E+00 | -2.6665883E+00 | -5.0900304E+00 | 3.0494654E+01 | -5.9566862E+01 | 6.1899306E+01 | -3.3974146E+01 | 7.7115783E+00 |
| 5 | -11.000009 | 1.7362114E-01 | 4.6656269E-01 | -2.0818076E+00 | 5.7429621E+00 | -1.3287926E+01 | 2.2382896E+01 | -2.3846225E+01 | 1.4396576E+01 | -3.7465075E+00 |
| 6 | -1.59147306 | -2.5895925E-01 | 1.9822934E+00 | -8.1603559E+00 | 2.4762588E+01 | -5.1329627E+01 | 7.041676E+01 | -6.0036367E+01 | 2.8495263E+01 | -5.7318709E+00 |
| 7 | -4.6826522 | -1.1445841E+00 | 2.3372792E+00 | -2.0740479E+00 | 1.6089639E+00 | -4.607822E+00 | 1.1004109E+01 | -1.252155E+01 | 6.7714644E+00 | -1.4304676E+00 |
| 8 | 8.1948068 | -1.0019513E-01 | 2.3105361E+00 | -1.0979934E+01 | 2.5500741E+01 | -3.5106918E+01 | 3.01182E+01 | -1.5798327E+01 | 4.6108156E+00 | -5.6948488E-01 |
| 9 | -10.9999907 | -3.3245143E-01 | 3.3921098E-01 | -2.0186301E-01 | 2.9119495E-01 | -3.9318287E-01 | 2.7695668E-01 | -9.2038045E-02 | 3.7785835E-03 | 3.7313039E-03 |
| 10 | -1.87054885 | 9.5601932E-02 | -2.3972682E-01 | 6.6282982E-01 | -1.2979349E+00 | 1.5240432E+00 | -1.0934613E+00 | 4.744932E-01 | -1.1425897E-01 | 1.1674273E-02 |
| 11 | -10.9999973 | 1.2495906E-02 | -3.5943822E-03 | 3.8650941E-02 | -2.0292572E-01 | 2.8972915E-01 | -2.0471669E-01 | 7.9861661E-02 | -1.6443269E-02 | 1.3904129E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0159 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
