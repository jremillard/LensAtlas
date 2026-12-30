# Miniature camera lens, 5 elements, 3.821 mm, f/2

- lens: US10739565B2/table-8
- source: US10739565B2
- example: Table 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.821
- f_number: 2
- half_field_deg: 39.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Communication Technologies (Changzhou) Co., Ltd. from the patent
"Camera optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.821 mm at
f/2, with a half field of 39.73 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.354 behind surface 1, as printed in the patent.
- F-number 2 (focal length divided by the printed entrance pupil diameter of 1.91 mm).
- Half field: 39.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.316 | 0.613 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 5.669 | 0.075 | air | asphere |
| 3 | 22.372 | 0.238 | 1.6614 / 20.41 | element 2, asphere |
| 4 | 5.063 | 0.397 | air | asphere |
| 5 | -8.248 | 0.349 | 1.6614 / 20.41 | element 3, asphere |
| 6 | -18.364 | 0.432 | air | asphere |
| 7 | -7.694 | 0.604 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -1.103 | 0.282 | air | asphere |
| 9 | -2.651 | 0.333 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.643 | 0.299 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 12 | infinity | 0.56 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.038401 | -1.0756E-02 | 8.3927E-02 | -3.394E-01 | 7.3877E-01 | -9.9462E-01 | 7.4666E-01 | -2.6875E-01 |
| 2 | -69.831 | -1.4014E-02 | -2.6541E-01 | 1.1848E+00 | -2.9104E+00 | 4.1601E+00 | -3.2327E+00 | 1.0053E+00 |
| 3 | 94.605 | -7.4178E-02 | 1.4182E-01 | 3.3335E-02 | -1.1134E-01 | 1.2533E-01 | -1.6778E-02 | -6.8937E-02 |
| 4 | 31.373 | -1.0066E-01 | 1.0523E+00 | -5.8677E+00 | 2.0972E+01 | -4.293E+01 | 4.6708E+01 | -2.1079E+01 |
| 5 | 93.025 | -2.3563E-01 | 4.7262E-01 | -3.1392E+00 | 1.1869E+01 | -2.5469E+01 | 2.9307E+01 | -1.4118E+01 |
| 6 | 60.121 | -1.7643E-01 | -1.2135E-02 | 3.1873E-01 | -7.8934E-01 | 1.0431E+00 | -6.3723E-01 | 1.441E-01 |
| 7 | 6.6037 | -8.2427E-02 | 8.4996E-02 | -1.3747E-01 | 1.3259E-01 | -6.079E-02 | 1.3137E-02 | -1.0879E-03 |
| 8 | -1.1202 | 2.2465E-01 | -2.2611E-01 | 1.8546E-01 | -9.256E-02 | 2.7348E-02 | -4.4567E-03 | 3.0592E-04 |
| 9 | -15.434 | -8.4893E-02 | 3.2502E-02 | -5.0685E-03 | 7.2159E-04 | -1.4686E-04 | 1.9136E-05 | -9.1703E-07 |
| 10 | -13.134 | -8.229E-02 | 3.6582E-02 | -1.4835E-02 | 3.8035E-03 | -6.0119E-04 | 5.3741E-05 | -1.9841E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.821 | mm | 0.0155 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.73 deg | 3.261 | mm | 0.0652 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
