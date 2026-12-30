# Miniature camera lens, 7 elements, 5.17 mm, f/1.4

- lens: US11366289B2/table-17
- source: US11366289B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.17
- f_number: 1.4
- half_field_deg: 40.09
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging
system". It has 7 elements and 14 aspheric surfaces. The focal length is 5.17 mm at f/1.4, with a
half field of 40.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2807 behind surface 1, as printed in the patent.
- F-number 1.4 (focal length divided by entrance pupil diameter).
- Half field: 40.09 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0594 | 0.4029 | 1.55 / 56.11 | element 1, asphere |
| 2 | 2.8561 | 0.2006 | air | asphere |
| 3 | 3.1968 | 0.8723 | 1.55 / 56.11 | element 2, asphere |
| 4 | -20.2481 | 0.0494 | air | asphere |
| 5 | 2.9675 | 0.308 | 1.67 / 20.37 | element 3, asphere |
| 6 | 2.0636 | 0.6605 | air | asphere |
| 7 | 130.3886 | 0.7012 | 1.55 / 56.11 | element 4, asphere |
| 8 | -4.8726 | 0.2614 | air | asphere |
| 9 | -1.8872 | 0.5132 | 1.68 / 19.25 | element 5, asphere |
| 10 | -2.7756 | 0.05 | air | asphere |
| 11 | 2.0866 | 0.5287 | 1.55 / 56.11 | element 6, asphere |
| 12 | 2.7346 | 0.6817 | air | asphere |
| 13 | 1.8493 | 0.5227 | 1.54 / 55.74 | element 7, asphere |
| 14 | 1.4607 | 0.4443 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.17 | filter or cover glass |
| 16 | infinity | 0.84 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.6513 | -1.8247E-02 | -2.5532E-03 | -1.0227E-03 | 3.5952E-03 | -3.7522E-03 | 1.9498E-03 | -5.5656E-04 | 8.5678E-05 | -5.5966E-06 |
| 2 | -0.6596 | -4.1506E-02 | -4.9553E-03 | -1.0497E-02 | 1.9252E-02 | -1.5489E-02 | 7.5764E-03 | -2.2183E-03 | 3.5454E-04 | -2.3634E-05 |
| 3 | -0.0132 | -1.6877E-02 | -1.0143E-02 | -2.9986E-03 | 5.892E-03 | -3.9555E-03 | 2.1445E-03 | -7.5689E-04 | 1.3898E-04 | -9.9997E-06 |
| 4 | 81.3379 | -4.9856E-03 | 1.2955E-02 | -3.4369E-02 | 3.3478E-02 | -1.8809E-02 | 6.5737E-03 | -1.4178E-03 | 1.7302E-04 | -9.0983E-06 |
| 5 | -0.0177 | -5.924E-02 | 3.7779E-02 | -5.0358E-02 | 4.7599E-02 | -2.9106E-02 | 1.1384E-02 | -2.796E-03 | 4.0081E-04 | -2.5871E-05 |
| 6 | -0.0042 | -6.5853E-02 | 2.6093E-02 | -1.5695E-02 | 2.6878E-03 | 5.144E-03 | -5.2261E-03 | 2.2226E-03 | -4.6284E-04 | 3.8719E-05 |
| 7 | 99 | -1.7867E-02 | 1.6134E-02 | -2.6067E-02 | 2.3463E-02 | -1.1999E-02 | 2.7844E-03 | 1.3112E-04 | -2.0855E-04 | 3.148E-05 |
| 8 | -1.7798 | -4.0067E-02 | 2.2256E-02 | -1.9524E-02 | 1.5176E-02 | -8.6793E-03 | 3.5702E-03 | -9.8564E-04 | 1.5558E-04 | -1.0217E-05 |
| 9 | -1.0168 | 1.6273E-02 | 1.9599E-03 | -3.4635E-03 | 5.6924E-03 | -3.8816E-03 | 1.6128E-03 | -4.0259E-04 | 5.4169E-05 | -3.0295E-06 |
| 10 | -0.7181 | -2.3915E-02 | 1.9187E-02 | -5.7732E-03 | 6.3874E-04 | 4.9534E-04 | -3.1152E-04 | 8.9504E-05 | -1.2986E-05 | 7.3841E-07 |
| 11 | -1.465E+00 | -3.3687E-02 | 1.5491E-02 | -9.4744E-03 | 3.31E-03 | -7.5329E-04 | 1.1062E-04 | -9.9092E-06 | 4.9133E-07 | -1.0358E-08 |
| 12 | -1.4086 | 1.019E-02 | -8.0708E-03 | 4.9968E-04 | 3.0672E-04 | -9.7955E-05 | 1.4921E-05 | -1.3298E-06 | 6.528E-08 | -1.344E-09 |
| 13 | -1.1584 | -1.2654E-01 | 3.563E-02 | -8.4905E-03 | 1.6842E-03 | -2.3561E-04 | 2.1242E-05 | -1.1781E-06 | 3.7078E-08 | -5.1502E-10 |
| 14 | -1.0196 | -1.3694E-01 | 4.3092E-02 | -1.1391E-02 | 2.2244E-03 | -3.0529E-04 | 2.8144E-05 | -1.6374E-06 | 5.3872E-08 | -7.6025E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.17 | mm | 0.0679 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17, 1.535 for 1.54 /
  55.74, 1.545 for 1.55 / 56.11, 1.667 for 1.67 / 20.37, 1.678 for 1.68 / 19.25 the focal length is
  5.17 mm and the rays meet; with the printed ones it is 5.11 mm. These finer indices are those of
  common plastics and glasses with the same Abbe number, our choice.
