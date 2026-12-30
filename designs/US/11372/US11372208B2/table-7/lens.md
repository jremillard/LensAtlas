# Miniature camera lens, 5 elements, 5.48 mm

- lens: US11372208B2/table-7
- source: US11372208B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.48
- half_field_deg: 30.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 5.48 mm, with a half field of 30.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4467 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 30.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4176 | 0.6516 | 1.55 / 56.1 | element 1, asphere |
| 2 | 14.5256 | 0.24 | air | asphere |
| 3 | -4.7525 | 0.23 | 1.64 / 23.5 | element 2, asphere |
| 4 | 6.5742 | 0.3914 | air | asphere |
| 5 | 98.8112 | 0.2453 | 1.67 / 20.4 | element 3, asphere |
| 6 | -17.7488 | 1.1026 | air | asphere |
| 7 | 3.0940 | 0.3295 | 1.55 / 56.1 | element 4, asphere |
| 8 | 1.7967 | 0.4008 | air | asphere |
| 9 | 6.7764 | 0.6713 | 1.64 / 23.5 | element 5, asphere |
| 10 | 5.7983 | 0.1574 | air | asphere |
| 11 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -9.3276 | 4.1524E-01 | -7.4419E-01 | 1.7702E+00 | -3.5984E+00 | 5.5755E+00 | -6.0101E+00 | 4.1924E+00 | -1.6897E+00 | 2.9883E-01 |
| 2 | -9.2723 | -1.2009E-02 | 7.8011E-02 | -3.7994E-01 | 1.4119E+00 | -3.3864E+00 | 5.1703E+00 | -4.8537E+00 | 2.5573E+00 | -5.7914E-01 |
| 3 | -3.5309 | 1.1402E-02 | 8.0007E-02 | 2.3759E-01 | -1.5432E+00 | 4.019E+00 | -6.0205E+00 | 5.2959E+00 | -2.5166E+00 | 4.871E-01 |
| 4 | -68.8602 | 4.2995E-02 | 2.4061E-01 | -6.5634E-01 | 2.3092E+00 | -5.6113E+00 | 8.9388E+00 | -8.4466E+00 | 4.2247E+00 | -7.8311E-01 |
| 5 | 99 | -1.5521E-01 | 1.2099E-01 | -2.4229E-01 | 1.2642E+00 | -3.4602E+00 | 6.0226E+00 | -6.3983E+00 | 3.7362E+00 | -9.2208E-01 |
| 6 | -99 | -1.1632E-01 | 1.9477E-01 | -5.6898E-01 | 1.8268E+00 | -3.5506E+00 | 4.4791E+00 | -3.5315E+00 | 1.5692E+00 | -3.0249E-01 |
| 7 | -4.885 | -1.4945E-01 | 3.1875E-02 | -4.9977E-02 | 6.8214E-02 | -5.2352E-02 | 2.628E-02 | -8.3396E-03 | 1.4965E-03 | -1.1546E-04 |
| 8 | -4.0933 | -8.3742E-02 | 1.728E-02 | -1.4135E-02 | 1.7387E-02 | -1.2299E-02 | 4.9697E-03 | -1.1495E-03 | 1.4217E-04 | -7.3182E-06 |
| 9 | 0.7072 | -6.0152E-02 | 3.8631E-02 | -1.7097E-02 | 4.8801E-03 | -1.0592E-03 | 1.9681E-04 | -2.7825E-05 | 2.3684E-06 | -8.6669E-08 |
| 10 | -69.6997 | -4.3112E-02 | 7.3788E-03 | -3.2209E-04 | 5.4347E-04 | -3.6486E-04 | 9.1289E-05 | -1.1142E-05 | 6.7297E-07 | -1.6184E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.48 | mm | 0.169 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.644 for 1.64 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 5.481 mm and the rays meet; with
  the printed ones it is 5.324 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
