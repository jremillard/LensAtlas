# Miniature camera lens, 7 elements, 5.04 mm, f/1.38

- lens: US12117671B2/table-10
- source: US12117671B2
- example: Table 7, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.04
- f_number: 1.38
- half_field_deg: 37.59
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens group". It
has 7 elements and 14 aspheric surfaces. The focal length is 5.04 mm at f/1.38, with a half field of
37.59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.7556 behind surface 1, as printed in the patent.
- F-number 1.38 (focal length divided by entrance pupil diameter).
- Half field: 37.59 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3539 | 1.03 | 1.55 / 56.11 | element 1, asphere |
| 2 | 13.7232 | 0.0943 | air | asphere |
| 3 | 4.3471 | 0.3009 | 1.68 / 19.25 | element 2, asphere |
| 4 | 2.6038 | 0.4879 | air | asphere |
| 5 | 6.2070 | 0.26 | 1.68 / 19.25 | element 3, asphere |
| 6 | 6.8920 | 0.1774 | air | asphere |
| 7 | 60.1009 | 0.5522 | 1.55 / 56.11 | element 4, asphere |
| 8 | -14.2171 | 0.3923 | air | asphere |
| 9 | 11.1334 | 0.4503 | 1.57 / 37.31 | element 5, asphere |
| 10 | 3.9816 | 0.1338 | air | asphere |
| 11 | 1.7793 | 0.4163 | 1.55 / 56.11 | element 6, asphere |
| 12 | 6.1471 | 0.8076 | air | asphere |
| 13 | -31.5408 | 0.4564 | 1.55 / 56.11 | element 7, asphere |
| 14 | 2.3506 | 0.2704 | air | asphere |
| 15 | infinity | 0.11 | 1.52 / 64.17 | filter or cover glass |
| 16 | infinity | 0.3374 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.006 | -9.6362E-04 | 2.7828E-03 | -5.9602E-03 | 7.0217E-03 | -5.0892E-03 | 2.2503E-03 | -5.9855E-04 | 8.7173E-05 | -5.5011E-06 | 0 | 0 | 0 | 0 | 0 |
| 2 | 15.9075 | -8.1826E-02 | 1.3566E-01 | -1.5119E-01 | 1.1714E-01 | -6.2663E-02 | 2.2451E-02 | -5.127E-03 | 6.7343E-04 | -3.8745E-05 | 0 | 0 | 0 | 0 | 0 |
| 3 | 2.5944 | -1.4092E-01 | 1.81E-01 | -1.731E-01 | 1.1499E-01 | -4.7009E-02 | 7.5965E-03 | 2.6467E-03 | -1.7396E-03 | 3.7735E-04 | -3.0682E-05 | 0 | 0 | 0 | 0 |
| 4 | 0.6207 | -8.7612E-02 | 6.8294E-02 | 2.5803E-02 | -1.9425E-01 | 3.2209E-01 | -2.9806E-01 | 1.6815E-01 | -5.6683E-02 | 1.0309E-02 | -7.479E-04 | 0 | 0 | 0 | 0 |
| 5 | 7.1648 | -5.361E-02 | 1.4004E-02 | -4.9327E-02 | 8.264E-02 | -9.6525E-02 | 6.659E-02 | -2.3925E-02 | 2.4973E-03 | 9.0491E-04 | -2.158E-04 | 0 | 0 | 0 | 0 |
| 6 | 8.5101 | -4.5901E-02 | -1.8247E-02 | 7.1164E-02 | -1.7043E-01 | 2.4826E-01 | -2.3716E-01 | 1.4884E-01 | -5.8581E-02 | 1.3056E-02 | -1.2529E-03 | 0 | 0 | 0 | 0 |
| 7 | 99 | -2.6362E-02 | -2.1276E-02 | 9.21E-02 | -2.112E-01 | 3.192E-01 | -3.2358E-01 | 2.2065E-01 | -9.9113E-02 | 2.7895E-02 | -4.4279E-03 | 3.0096E-04 | 0 | 0 | 0 |
| 8 | -10.3138 | -4.3655E-02 | -7.8832E-03 | 5.3658E-02 | -1.0341E-01 | 5.6615E-02 | 1.1414E-01 | -2.6788E-01 | 2.7157E-01 | -1.6479E-01 | 6.3403E-02 | -1.5201E-02 | 2.0774E-03 | -1.2375E-04 | 0 |
| 9 | 7.3789 | -8.8365E-02 | 1.3633E-01 | -3.1154E-01 | 5.7671E-01 | -7.9578E-01 | 7.8071E-01 | -5.4133E-01 | 2.6502E-01 | -9.0717E-02 | 2.1159E-02 | -3.183E-03 | 2.7347E-04 | -9.25E-06 | -1.273E-07 |
| 10 | -7.9675 | -2.4707E-01 | 2.5861E-01 | -2.4568E-01 | 1.931E-01 | -1.2458E-01 | 6.3459E-02 | -2.459E-02 | 7.0032E-03 | -1.3904E-03 | 1.7488E-04 | -1.0767E-05 | -1.6901E-07 | 6.4688E-08 | -2.6717E-09 |
| 11 | -0.9049 | -1.4445E-01 | 1.1192E-01 | -9.6145E-02 | 5.8955E-02 | -2.5958E-02 | 7.8938E-03 | -1.6491E-03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 12 | 4.9427 | 7.3632E-02 | -6.3951E-02 | 2.1175E-02 | 1.0685E-03 | -5.1263E-03 | 2.6677E-03 | -7.4639E-04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -6.9941 | -1.5342E-01 | 6.6774E-02 | 1.3077E-02 | -1.0584E-02 | 1.2175E-02 | -5.8568E-03 | 1.6962E-03 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 14 | -7.3276 | -1.0503E-01 | 5.9369E-02 | -2.5306E-02 | 6.3359E-03 | -3.3916E-04 | -3.6503E-04 | 1.499E-04 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.04 | mm | 0.0848 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17, 1.546 for 1.55 /
  56.11, 1.567 for 1.57 / 37.31, 1.678 for 1.68 / 19.25 the focal length is 5.034 mm and the rays
  meet; with the printed ones it is 4.964 mm. These finer indices are those of common plastics and
  glasses with the same Abbe number, our choice.
- Rays in the inner 85 percent of the aperture meet within 2.8 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
