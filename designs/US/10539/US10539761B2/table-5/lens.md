# Miniature camera lens, 6 elements, 3.944 mm, f/2.1

- lens: US10539761B2/table-5
- source: US10539761B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.944
- f_number: 2.1
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 3.944 mm at f/2.1, with a half field of
37.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.03 behind surface 1, as printed in the patent.
- F-number 2.1 (focal length divided by entrance pupil diameter).
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8521 | 0.23 | 1.7618 / 26.52 | element 1, asphere |
| 2 | 1.8910 | 0.026 | air | asphere |
| 3 | 1.7991 | 0.537 | 1.5917 / 60.64 | element 2, asphere |
| 4 | -14.4315 | 0.71 | air | asphere |
| 5 | -17.2841 | 0.326 | 1.6713 / 19.24 | element 3, asphere |
| 6 | 9.1786 | 0.337 | air | asphere |
| 7 | -2.6016 | 0.55 | 1.5449 / 55.93 | element 4, asphere |
| 8 | -1.7295 | 0.03 | air | asphere |
| 9 | 3.3878 | 0.612 | 1.5352 / 56.09 | element 5, asphere |
| 10 | -9.6253 | 0.746 | air | asphere |
| 11 | -1.9211 | 0.23 | 1.5352 / 56.09 | element 6, asphere |
| 12 | 4.1161 | 0.159 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.6013 | -5.8071E-02 | -2.7901E-02 | 2.0114E-02 | -1.1165E-01 | 2.3304E-01 | -2.1075E-01 | 7.1677E-02 |
| 2 | -5.3397 | -2.6958E-02 | 9.7605E-03 | -2.2885E-01 | 3.9333E-01 | -3.64E-01 | 1.6332E-01 | -2.493E-02 |
| 3 | -6.7653 | 1.022E-01 | 1.5532E-02 | -1.1528E-01 | 1.7861E-01 | -7.0709E-02 | -1.9642E-02 | 6.7543E-03 |
| 4 | -167.12 | -1.7084E-02 | 1.5963E-02 | 1.2328E-01 | -1.9666E-01 | 3.1382E-01 | -2.4952E-01 | 5.6671E-02 |
| 5 | 104.52 | -1.8995E-01 | -1.213E-02 | 8.8866E-02 | -2.6016E-02 | -2.2901E-02 | 2.7857E-02 | -1.5849E-02 |
| 6 | 30.429 | -1.5515E-01 | 1.38E-02 | 2.118E-02 | 3.0175E-03 | 6.2626E-04 | -5.0195E-03 | 1.6893E-03 |
| 7 | 2.146 | 8.7811E-02 | -6.2101E-02 | 1.1663E-02 | 8.7371E-03 | -1.4881E-03 | -3.5971E-03 | 1.8338E-03 |
| 8 | -4.0473 | -7.1177E-02 | 2.0484E-02 | -4.9132E-03 | -1.641E-03 | -5.2078E-04 | 7.1492E-07 | 1.584E-04 |
| 9 | 1.8005 | -4.9232E-02 | 5.8862E-03 | -3.3241E-03 | -6.9246E-04 | 1.419E-04 | 5.5517E-05 | -1.228E-05 |
| 10 | 17.881 | 4.38E-03 | -9.9861E-03 | 2.4234E-04 | 1.9875E-04 | 2.9567E-05 | 3.7355E-06 | 5.5556E-07 |
| 11 | -1.008 | -3.989E-02 | 1.0064E-02 | 1.3374E-03 | -8.9308E-05 | -3.1641E-05 | -3.4969E-06 | 7.8767E-07 |
| 12 | -17.737 | -5.2056E-02 | 1.5052E-02 | -1.6423E-03 | -2.9239E-05 | 1.0395E-05 | 9.2781E-07 | -1.3474E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.944 | mm | 0.0158 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.4 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 15, 16.
