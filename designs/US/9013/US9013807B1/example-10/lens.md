# Miniature camera lens, 6 elements, 3.63 mm, f/2.1

- lens: US9013807B1/example-10
- source: US9013807B1
- example: Example 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 2.1
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
3.63 mm at f/2.1, with a half field of 43.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.1 (focal length divided by entrance pupil diameter).
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.123 | air | stop |
| 2 | -57.637 | 0.777 | 1.530 / 55.8 | element 1, asphere |
| 3 | -1.702 | 0.1 | air | asphere |
| 4 | 3.457 | 0.273 | 1.650 / 21.4 | element 2, asphere |
| 5 | 1.839 | 0.533 | air | asphere |
| 6 | -10.020 | 0.6 | 1.530 / 55.8 | element 3, asphere |
| 7 | 10.034 | 0.271 | air | asphere |
| 8 | 15.894 | 0.914 | 1.530 / 55.8 | element 4, asphere |
| 9 | -1.469 | 0.12 | air | asphere |
| 10 | -2.360 | 0.35 | 1.639 / 23.5 | element 5, asphere |
| 11 | -3.906 | 0.1 | air | asphere |
| 12 | 1.363 | 0.518 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.934 | 1 | air | asphere |
| 14 | infinity | 0.32 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.218 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -20 | -6.8266E-02 | -4.1041E-02 | 7.153E-03 | -3.8933E-03 | -4.3374E-02 | 2.3079E-02 |
| 3 | -4.6527 | -1.0173E-01 | -1.0998E-02 | 1.2422E-02 | -1.1494E-02 | -3.2138E-03 | 1.5164E-03 |
| 4 | -19.765 | -2.11E-02 | -3.2657E-03 | 1.3146E-02 | -1.2842E-02 | 5.7218E-03 | -8.8417E-04 |
| 5 | -7.4571 | 8.4845E-03 | -9.4073E-03 | 7.0189E-03 | -4.5206E-03 | 1.6894E-03 | -2.3893E-04 |
| 6 | 2.9861 | -2.5447E-02 | 7.0844E-03 | 1.169E-02 | -4.4677E-03 | 4.7949E-04 | 0 |
| 7 | -20 | -3.4044E-02 | -7.8072E-03 | 3.2627E-03 | -1.1558E-03 | 2.7053E-04 | 0 |
| 8 | -5.0792 | 1.1994E-02 | -3.8728E-03 | -7.9953E-03 | 4.2012E-03 | -1.0207E-03 | 1.0469E-04 |
| 9 | -2.0592 | 2.5636E-02 | -5.3218E-03 | 7.8239E-05 | 1.2443E-04 | 2.1946E-05 | 0 |
| 10 | -14.462 | 1.1672E-02 | -5.4624E-04 | -7.6832E-05 | 1.0677E-05 | -1.5955E-06 | 0 |
| 11 | -95.53 | -1.3041E-03 | 9.0596E-03 | -4.4066E-03 | 9.5925E-04 | -1.0114E-04 | 4.1642E-06 |
| 12 | -1 | -8.7064E-02 | 4.7625E-03 | 5.8995E-04 | -6.4917E-05 | -2.16E-06 | 3.1951E-07 |
| 13 | -1.9442 | -4.6232E-02 | 6.4473E-03 | -4.9717E-04 | 1.7588E-05 | -2.0467E-07 | -4.9869E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
