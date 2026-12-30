# Miniature camera lens, 5 elements, 2.98 mm

- lens: US10921560B2/table-4
- source: US10921560B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- half_field_deg: 45.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical imaging lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.98 mm, with a half
field of 45.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1713 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 45.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4080 | 0.4647 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.5668 | 0.3692 | air | asphere |
| 3 | -5.7515 | 0.24 | 1.67 / 20.4 | element 2, asphere |
| 4 | 13.0990 | 0.03 | air | asphere |
| 5 | 13.0959 | 0.7135 | 1.55 / 56.1 | element 3, asphere |
| 6 | -2.5855 | 0.1671 | air | asphere |
| 7 | -4.5392 | 0.4702 | 1.55 / 56.1 | element 4, asphere |
| 8 | -0.9571 | 0.3755 | air | asphere |
| 9 | -1.8143 | 0.3447 | 1.55 / 56.1 | element 5, asphere |
| 10 | 1.4081 | 0.3859 | air | asphere |
| 11 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 12 | infinity | 0.3514 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.489 | -3.6729E-02 | 6.3341E-01 | -5.7592E+00 | 3.1842E+01 | -1.1053E+02 | 2.4248E+02 | -3.2672E+02 | 2.4697E+02 | -8.048E+01 |
| 2 | -64.745 | 1.9468E-01 | -5.489E-01 | 1.866E+00 | -5.9632E+00 | 1.1579E+01 | -1.1589E+01 | 9.7014E-01 | 5.3507E+00 | -2.2065E+00 |
| 3 | 35.2665 | -2.4465E-01 | 4.9088E-01 | -6.7769E+00 | 4.9422E+01 | -2.2272E+02 | 6.0894E+02 | -9.9405E+02 | 8.8818E+02 | -3.3572E+02 |
| 4 | -99 | 2.1837E-02 | -1.9427E+00 | 9.7097E+00 | -2.8065E+01 | 5.0398E+01 | -5.4872E+01 | 3.4033E+01 | -1.0373E+01 | 1.0164E+00 |
| 5 | 30.8855 | 1.8383E-01 | -2.5236E+00 | 1.1372E+01 | -3.1307E+01 | 5.5384E+01 | -6.207E+01 | 4.2503E+01 | -1.6233E+01 | 2.6526E+00 |
| 6 | 0.5694 | 6.0199E-02 | -5.4389E-01 | 1.9434E-01 | 9.9185E-01 | -1.6566E+00 | 1.0544E+00 | -2.3972E-01 | 0 | 0 |
| 7 | 9.4085 | 1.7648E-01 | -3.2546E-01 | -8.113E-01 | 2.5727E+00 | -2.7849E+00 | 1.5312E+00 | -4.2391E-01 | 4.0605E-02 | 2.578E-03 |
| 8 | -3.8784 | 8.9828E-03 | 9.8804E-02 | -6.8025E-01 | 1.2111E+00 | -9.6806E-01 | 4.165E-01 | -1.0057E-01 | 1.2879E-02 | -6.8365E-04 |
| 9 | -0.0691 | 2.4202E-01 | -9.2651E-01 | 1.662E+00 | -1.7276E+00 | 1.107E+00 | -4.3749E-01 | 1.0395E-01 | -1.3659E-02 | 7.6617E-04 |
| 10 | -2.5457 | -2.9784E-01 | 2.7344E-01 | -1.7542E-01 | 7.8135E-02 | -2.4402E-02 | 5.2549E-03 | -7.4082E-04 | 6.1135E-05 | -2.2229E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.039 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.4 deg | 3.01 | mm | 0.0602 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A12 of surface 4 is 5.0398E+01, the patent text has 5.0398E-01. Only so do the
  rays of the whole field meet; a sign was lost in the power of ten. The other examples of the
  patent have it so too.
- Misprint corrected: A12 of surface 3 is -2.2272E+02, the patent text has -2.2272E-02. Only so do
  the rays of the whole field meet; a sign was lost in the power of ten. The other examples of the
  patent have it so too.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 2.984 mm and the rays meet; with the printed ones it is
  2.948 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
