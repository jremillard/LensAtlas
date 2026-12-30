# Miniature camera lens, 6 elements, 3.98 mm, f/1.68

- lens: US11693214B2/table-2
- source: US11693214B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.98
- f_number: 1.68
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.98 mm at f/1.68, with a half field
of 41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4178 behind surface 1, as printed in the patent.
- F-number 1.68 (focal length divided by entrance pupil diameter).
- Half field: 41 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6265 | 0.9317 | 1.50 / 81.6 | element 1, asphere |
| 2 | 9.5219 | 0.1069 | air | asphere |
| 3 | 2.9243 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.1215 | 0.345 | air | asphere |
| 5 | 9.4949 | 0.4642 | 1.55 / 56.1 | element 3, asphere |
| 6 | 9.1324 | 0.2869 | air | asphere |
| 7 | -7.9254 | 0.4716 | 1.54 / 55.9 | element 4, asphere |
| 8 | -1.9197 | 0.03 | air | asphere |
| 9 | 85.4697 | 0.3899 | 1.65 / 23.5 | element 5, asphere |
| 10 | -75.4463 | 0.1365 | air | asphere |
| 11 | 3.2865 | 0.3347 | 1.54 / 55.9 | element 6, asphere |
| 12 | 1.1034 | 0.5654 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass, conic |
| 14 | infinity | 0.32113 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.7251 | 6.7997E-02 | -1.0838E-02 | -1.3608E-02 | 2.6747E-02 | -2.8199E-02 | -2.755E-03 | 0 |
| 2 | -69.9 | -1.2817E-01 | 1.92E-01 | -2.0493E-01 | 9.1988E-02 | -7.8504E-03 | -1.4426E-04 | 0 |
| 3 | -15.8914 | -1.177E-01 | 2.5939E-01 | -2.3979E-01 | 2.0491E-01 | -2.518E-01 | -7.7637E-02 | 0 |
| 4 | -15.2857 | 6.8034E-02 | -6.1153E-02 | 3.9792E-01 | -8.4952E-01 | 1.1184E+00 | 3.3172E-01 | 0 |
| 5 | -27.3363 | -1.2157E-01 | -1.001E-01 | 5.6687E-01 | -1.6551E+00 | 2.6813E+00 | 8.1982E-01 | 0 |
| 6 | -68.9242 | -8.1545E-02 | 1.2847E-02 | -1.9958E-01 | 3.3446E-01 | -2.9092E-01 | -1.882E-02 | 0 |
| 7 | -22.7422 | 1.8502E-02 | 1.7304E-01 | -4.7368E-01 | 4.7737E-01 | -2.6772E-01 | 7.4387E-02 | -6.8273E-03 |
| 8 | -9.9311 | -4.9933E-03 | 1.0585E-01 | -2.7614E-01 | 2.9143E-01 | -1.5441E-01 | -4.1718E-03 | 0 |
| 9 | -69.9 | 1.7488E-01 | -3.7184E-01 | 2.4379E-01 | -9.9592E-02 | 3.0269E-02 | 4.57E-04 | 0 |
| 10 | -42.4089 | 1.8257E-01 | -3.7618E-01 | 2.7075E-01 | -1.1502E-01 | 3.0228E-02 | 2.6014E-04 | 0 |
| 11 | -68.3428 | -2.4321E-01 | 3.2139E-02 | 6.848E-02 | -4.0675E-02 | 1.0132E-02 | 5.7167E-05 | 0 |
| 12 | -6.9622 | -1.9844E-01 | 1.2031E-01 | -4.3468E-02 | 9.5673E-03 | -1.2854E-03 | -2.6916E-06 | 0 |
| 13 | 14 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.98 | mm | 0.0486 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.497 for 1.50 / 81.6, 1.517 for 1.52 / 64.2,
  1.535 for 1.54 / 55.9, 1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the
  focal length is 3.976 mm and the rays meet; with the printed ones it is 3.938 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 15.
