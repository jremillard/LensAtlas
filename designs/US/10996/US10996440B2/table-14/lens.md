# Miniature camera lens, 6 elements, 3.89 mm, f/1.69

- lens: US10996440B2/table-14
- source: US10996440B2
- example: Table 14, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 1.69
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICAL CO., LTD. from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.89 mm at f/1.69, with a half field
of 37.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.4604 behind surface 1, as printed in the patent.
- F-number 1.69 (focal length divided by entrance pupil diameter).
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5356 | 0.7668 | 1.55 / 56.1 | element 1, asphere |
| 2 | 98.6466 | 0.0514 | air | asphere |
| 3 | 5.3478 | 0.25 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.1524 | 0.3725 | air | asphere |
| 5 | 14.4638 | 0.4038 | 1.52 / 63.5 | element 3, asphere |
| 6 | -11.6239 | 0.1876 | air | asphere |
| 7 | -2.2134 | 0.3362 | 1.65 / 23.5 | element 4, asphere |
| 8 | -18.9532 | 0.0739 | air | asphere |
| 9 | 2.6539 | 0.5942 | 1.65 / 23.5 | element 5, asphere |
| 10 | -128.1819 | 0.1282 | air | asphere |
| 11 | 2.1082 | 0.5646 | 1.54 / 55.9 | element 6, asphere |
| 12 | 1.3621 | 0.6503 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.2485 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.1537 | -2.6734E-03 | 2.8788E-02 | -7.2274E-02 | 8.5703E-02 | -5.7152E-02 | 1.665E-02 | -3.5232E-03 | 0 |
| 2 | 63 | -8.4725E-02 | 3.3439E-01 | -7.3929E-01 | 9.9071E-01 | -8.2584E-01 | 3.7933E-01 | -7.332E-02 | 0 |
| 3 | -46.0784 | -1.1471E-01 | 4.8883E-01 | -1.0638E+00 | 1.6099E+00 | -1.5274E+00 | 8.1892E-01 | -1.8189E-01 | 0 |
| 4 | 3.886 | -1.437E-01 | 2.8794E-01 | -7.7661E-01 | 1.7014E+00 | -2.6215E+00 | 2.3181E+00 | -8.8852E-01 | 0 |
| 5 | -23.354 | -8.9901E-02 | -4.5815E-02 | -2.3247E-02 | 0 | 0 | 0 | 0 | 0 |
| 6 | 42.3839 | -6.0134E-02 | 4.6464E-05 | -7.8916E-02 | 5.419E-02 | 0 | 0 | 0 | 0 |
| 7 | -0.8015 | -6.4395E-02 | 2.1801E-01 | -3.2314E-01 | 2.6246E-01 | -8.4115E-02 | 0 | 0 | 0 |
| 8 | 63 | -3.2835E-01 | 4.7779E-01 | -5.3872E-01 | 4.1605E-01 | -1.6523E-01 | 2.0296E-02 | 4.5789E-03 | -1.1097E-03 |
| 9 | -10.3402 | -8.5144E-02 | 1.1929E-01 | -1.5989E-01 | 9.0814E-02 | -2.4491E-02 | 3.1003E-03 | -1.3241E-04 | -2.3646E-06 |
| 10 | 63 | 6.2894E-03 | 8.1076E-02 | -1.2829E-01 | 7.7382E-02 | -2.5977E-02 | 5.1928E-03 | -5.7529E-04 | 2.6962E-05 |
| 11 | -4.1924 | -3.9261E-01 | 2.881E-01 | -1.2956E-01 | 3.2272E-02 | -2.5605E-03 | -5.7328E-04 | 1.402E-04 | -8.7706E-06 |
| 12 | -1.3297 | -3.4135E-01 | 2.3259E-01 | -1.2287E-01 | 4.3972E-02 | -1.0001E-02 | 1.3633E-03 | -1.0026E-04 | 3.0191E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0377 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.546 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 3.898 mm
  and the rays meet; with the printed ones it is 3.859 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
