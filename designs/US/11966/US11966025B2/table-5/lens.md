# Miniature camera lens, 9 elements, 3.877 mm, f/1.9

- lens: US11966025B2/table-5
- source: US11966025B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.877
- f_number: 1.9
- half_field_deg: 36.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Raytech Optical (Changzhou) Co., Ltd from the patent "Camera optical
lens". It has 9 elements and 18 aspheric surfaces. The focal length is 3.877 mm at f/1.9, with a
half field of 36.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.297 | air | stop in the patent, stop |
| 2 | 1.831 | 0.202 | 1.544 / 55.9 | 1 in the patent, element 1, asphere |
| 3 | 1.4 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.472 | 0.515 | 1.544 / 55.9 | 3 in the patent, element 2, asphere |
| 5 | 19.898 | 0.055 | air | 4 in the patent, asphere |
| 6 | 3.344 | 0.264 | 1.639 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 1.773 | 0.144 | air | 6 in the patent, asphere |
| 8 | 4.661 | 0.484 | 1.544 / 55.9 | 7 in the patent, element 4, asphere |
| 9 | -25.659 | 0.15 | air | 8 in the patent, asphere |
| 10 | -10.753 | 0.273 | 1.544 / 55.9 | 9 in the patent, element 5, asphere |
| 11 | -11.57 | 0.174 | air | 10 in the patent, asphere |
| 12 | -38.571 | 0.322 | 1.544 / 55.9 | 11 in the patent, element 6, asphere |
| 13 | -11.282 | 0.083 | air | 12 in the patent, asphere |
| 14 | -2.647 | 0.22 | 1.639 / 23.5 | 13 in the patent, element 7, asphere |
| 15 | -3.42 | 0.043 | air | 14 in the patent, asphere |
| 16 | 2.403 | 0.616 | 1.544 / 55.9 | 15 in the patent, element 8, asphere |
| 17 | 4.271 | 0.436 | air | 16 in the patent, asphere |
| 18 | 6.696 | 0.419 | 1.535 / 55.7 | 17 in the patent, element 9, asphere |
| 19 | 1.647 | 0.35 | air | 18 in the patent, asphere |
| 20 | infinity | 0.21 | 1.517 / 64.2 | 19 in the patent |
| 21 | infinity | 0.092 | air | 20 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15808 | -1.1222E-02 | -1.9743E-02 | 5.6408E-02 | -6.3535E-02 | 4.3193E-02 | -1.3272E-02 | 1.1569E-03 |
| 3 | -0.60168 | -4.4107E-02 | -1.2365E-02 | -2.4075E-03 | 5.2116E-03 | 1.0662E-02 | 7.5511E-03 | -7.4303E-03 |
| 4 | -0.27275 | -2.3651E-02 | -1.5823E-02 | -2.4582E-03 | 3.3604E-03 | 3.8679E-03 | 2.1599E-03 | 8.9408E-04 |
| 5 | 334.48 | -1.1749E-01 | 3.5763E-01 | -5.032E-01 | 3.7157E-01 | -1.5573E-01 | 2.6252E-02 | 7.7708E-03 |
| 6 | -41.773 | -1.6324E-01 | 3.8341E-01 | -5.2645E-01 | 3.7252E-01 | -1.4518E-01 | 3.2962E-02 | -1.1045E-03 |
| 7 | -15.131 | 9.8608E-02 | -2.3827E-01 | 4.6794E-01 | -5.4874E-01 | 3.2861E-01 | -5.7347E-02 | -8.3229E-03 |
| 8 | -7.5698 | -9.7336E-03 | -2.3412E-02 | 3.389E-02 | -2.7703E-02 | 3.0701E-02 | -5.1594E-03 | 3.0602E-04 |
| 9 | 468.75 | -6.1782E-03 | -3.8336E-02 | 5.5416E-03 | 2.7125E-03 | 4.6707E-03 | -2.0306E-04 | -2.8753E-03 |
| 10 | 89.031 | -4.0085E-02 | 1.8497E-02 | -1.5709E-02 | -6.1288E-03 | -2.9461E-03 | -1.5183E-03 | 1.8159E-04 |
| 11 | 82.936 | -4.6678E-02 | -4.5625E-03 | 1.0825E-02 | -1.2162E-02 | -5.243E-03 | -3.516E-04 | 2.0405E-03 |
| 12 | -18398 | -3.4245E-02 | -5.6962E-02 | -3.0238E-02 | 3.393E-03 | 1.8507E-03 | 2.2296E-03 | 1.7756E-03 |
| 13 | 70.458 | -1.158E-01 | 1.0323E-01 | -1.2717E-01 | -1.2329E-01 | 3.1046E-01 | -2.0413E-01 | 4.6259E-02 |
| 14 | 1.1627 | -2.7844E-02 | 2.3511E-01 | -4.2621E-01 | 3.9831E-01 | -1.7397E-01 | 2.4614E-02 | 9.9334E-04 |
| 15 | -31.975 | -1.4553E-01 | 2.5575E-01 | -3.0537E-01 | 2.1777E-01 | -8.0348E-02 | 1.1722E-02 | -4.3726E-05 |
| 16 | -15.183 | -6.0073E-02 | 4.9964E-02 | -9.7015E-02 | 5.2313E-02 | -1.5807E-02 | 2.8776E-03 | -1.366E-04 |
| 17 | -40.267 | -1.7112E-02 | 1.1966E-02 | -2.5926E-02 | 1.1171E-02 | -1.7463E-03 | 8.2123E-05 | 1.1504E-06 |
| 18 | -5.3612 | -3.4608E-01 | 1.8601E-01 | -5.847E-02 | 1.3615E-02 | -2.2577E-03 | 2.3047E-04 | -1.1241E-05 |
| 19 | -2.8152 | -2.4102E-01 | 1.5843E-01 | -7.4356E-02 | 2.2805E-02 | -4.1899E-03 | 4.1311E-04 | -1.6787E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.877 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.05 deg | 2.9 | mm | 0.058 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
