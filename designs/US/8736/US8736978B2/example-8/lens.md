# Miniature camera lens, 5 elements, 3.58 mm, f/2.2

- lens: US8736978B2/example-8
- source: US8736978B2
- example: Example 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.58
- f_number: 2.2
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Single focus optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.58 mm at f/2.2,
with a half field of 36.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop |
| 2 | 1.534 | 0.521 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.848 | 0.046 | air | asphere |
| 4 | -3.916 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | -46.330 | 0.425 | air | asphere |
| 6 | -3.244 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | -8.919 | 0.225 | air | asphere |
| 8 | -2.630 | 0.943 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.795 | 0.135 | air | asphere |
| 10 | 9.277 | 0.497 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.873 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 13 | infinity | 0.584 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -7.6539 | 2.5089E-01 | -2.733E-01 | 3.4514E-01 | -5.5748E-01 | 5.9544E-01 | -3.8856E-01 |
| 3 | -49.861 | 7.1462E-02 | -5.3587E-05 | -4.8162E-01 | 3.4235E-01 | 2.6551E-01 | -3.0024E-01 |
| 4 | -44.2 | 1.131E-01 | -1.015E-01 | -6.1365E-02 | -2.6477E-01 | 8.5856E-01 | -4.8607E-01 |
| 5 | -50 | 8.5394E-02 | -2.6202E-01 | 3.762E-01 | -5.0021E-01 | 3.675E-01 | -1.5325E-01 |
| 6 | -28.887 | -2.9105E-01 | -3.5404E-01 | 4.0276E-01 | -1.1444E-01 | -2.2031E-02 | 0 |
| 7 | -34.073 | -3.5751E-02 | -2.7637E-01 | 3.3708E-01 | -6.6294E-02 | -6.9544E-04 | 0 |
| 8 | -17.986 | -2.7174E-02 | 7.044E-02 | -2.6542E-01 | 3.5026E-01 | -1.9067E-01 | 3.8266E-02 |
| 9 | -3.5113 | -1.6493E-01 | 1.613E-01 | -1.4959E-01 | 8.6366E-02 | -2.0065E-02 | 9.6608E-04 |
| 10 | -55.539 | -7.1712E-02 | -9.1102E-03 | 2.1507E-02 | -7.4391E-03 | 1.0934E-03 | -6.0807E-05 |
| 11 | -5.8131 | -7.6893E-02 | 2.9708E-02 | -9.5702E-03 | 2.0066E-03 | -2.3676E-04 | 1.155E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.58 | mm | 0.0143 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
