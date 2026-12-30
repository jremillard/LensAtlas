# Miniature camera lens, 5 elements, 1.89 mm, f/2.2

- lens: US10976524B2/example-4
- source: US10976524B2
- example: Example 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.89
- f_number: 2.2
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Five-piece optical lens
system with a wide field of view". It has 5 elements and 10 aspheric surfaces. The focal length is
1.89 mm at f/2.2, with a half field of 41.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | -2.750 | 0.451 | 1.54 / 55.9 | element 1, asphere |
| 3 | -30.842 | 0.667 | air | asphere |
| 4 | infinity | 0.004 | air | stop |
| 5 | 4.216 | 0.965 | 1.54 / 55.9 | element 2, asphere |
| 6 | -0.954 | 0.03 | air | asphere |
| 7 | 3.871 | 0.291 | 1.66 / 20.4 | element 3, asphere |
| 8 | 1.335 | 0.457 | air | asphere |
| 9 | -2.770 | 0.807 | 1.54 / 55.9 | element 4, asphere |
| 10 | -0.952 | 0.14 | air | asphere |
| 11 | 1.145 | 0.353 | 1.66 / 20.4 | element 5, asphere |
| 12 | 0.637 | 0.5 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.325 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -38.915 | 1.3206E-01 | -3.4944E-02 | -1.0865E-02 | 1.7466E-02 | -6.5956E-03 | 7.7302E-04 | 0 |
| 3 | 21.855 | 4.6416E-01 | -5.3429E-01 | 1.4047E+00 | -2.63E+00 | 2.9214E+00 | -1.2602E+00 | 0 |
| 5 | 10.867 | -1.1409E-02 | -9.1234E-01 | 1.0229E+01 | -7.6253E+01 | 3.1269E+02 | -6.8127E+02 | 6.1257E+02 |
| 6 | -1.2031 | 3.3592E-01 | -2.1561E+00 | 8.5154E+00 | -2.2613E+01 | 3.5169E+01 | -2.9921E+01 | 1.0595E+01 |
| 7 | -22.226 | 1.2319E-02 | -1.1774E+00 | 4.8799E+00 | -1.1403E+01 | 1.5062E+01 | -1.074E+01 | 3.1646E+00 |
| 8 | -1.9702 | -3.1249E-01 | 4.2522E-01 | -4.2666E-01 | 2.6553E-01 | -1.0064E-01 | 2.0741E-02 | -1.9744E-03 |
| 9 | 2.3038 | 2.2949E-01 | -2.7552E-01 | 2.8656E-01 | -1.4468E-01 | 2.8307E-02 | 2.6683E-03 | -1.3892E-03 |
| 10 | -1.2894 | 9.5956E-02 | 5.425E-02 | -2.5737E-01 | 3.0207E-01 | -1.5162E-01 | 3.5178E-02 | -3.1223E-03 |
| 11 | -7.6906 | -1.7066E-01 | 1.0584E-02 | 2.3344E-02 | -1.3031E-02 | 3.8723E-03 | -5.9849E-04 | 3.656E-05 |
| 12 | -3.5444 | -1.8094E-01 | 9.868E-02 | -3.7097E-02 | 8.7051E-03 | -1.2179E-03 | 8.9474E-05 | -2.4637E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.89 | mm | 0.0435 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9
  the focal length is 1.895 mm and the rays meet; with the printed ones it is 1.927 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
