# Miniature camera lens, 5 elements, 3.894 mm, f/1.89

- lens: US10775587B2/table-2
- source: US10775587B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.894
- f_number: 1.89
- half_field_deg: 39.53
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Communication Technologies (Changzhou) Co., Ltd. from the patent
"Camera optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.894 mm at
f/1.89, with a half field of 39.53 degrees.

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
- Half field: 39.535 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.412 | air | stop in the patent, stop |
| 2 | 1.369 | 0.651 | 1.5441 / 56.12 | 1 in the patent, element 1, asphere |
| 3 | 6.505 | 0.088 | air | 2 in the patent, asphere |
| 4 | -55.344 | 0.215 | 1.847 / 23.8 | 3 in the patent, element 2, asphere |
| 5 | 7.397 | 0.435 | air | 4 in the patent, asphere |
| 6 | -8.382 | 0.255 | 2.024 / 20.41 | 5 in the patent, element 3, asphere |
| 7 | -10.024 | 0.412 | air | 6 in the patent, asphere |
| 8 | -6.086 | 0.718 | 1.5441 / 56.12 | 7 in the patent, element 4, asphere |
| 9 | -1.087 | 0.336 | air | 8 in the patent, asphere |
| 10 | -2.583 | 0.377 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | 1.87 | 0.363 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.544 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.016377 | -7.4167E-03 | 7.1564E-02 | -1.9975E-01 | 3.4608E-01 | -3.8271E-01 | 2.5458E-01 | -8.1415E-02 |
| 3 | -70.014 | 6.2432E-03 | -1.5746E-01 | 6.461E-01 | -1.371E+00 | 1.6516E+00 | -1.0795E+00 | 2.9112E-01 |
| 4 | 99.005 | -9.9664E-03 | 1.0464E-01 | -2.787E-02 | -6.2843E-02 | 6.7391E-02 | -8.9385E-03 | -1.6333E-03 |
| 5 | 31.155 | -1.5741E-02 | 6.6423E-01 | -3.185E+00 | 9.8108E+00 | -1.7071E+01 | 1.5582E+01 | -5.7877E+00 |
| 6 | 87.074 | -1.7794E-01 | 3.3579E-01 | -1.7536E+00 | 5.5376E+00 | -1.0168E+01 | 9.8691E+00 | -3.8933E+00 |
| 7 | 7.8801 | -1.3753E-01 | 3.7414E-03 | 1.5635E-01 | -3.9659E-01 | 4.2934E-01 | -1.8481E-01 | 1.9001E-02 |
| 8 | 7.3876 | -7.7688E-02 | 6.8501E-02 | -7.5199E-02 | 6.1766E-02 | -2.4337E-02 | 4.3987E-03 | -3.0737E-04 |
| 9 | -0.85912 | 1.5242E-01 | -1.3689E-01 | 1.0527E-01 | -4.3231E-02 | 1.071E-02 | -1.535E-03 | 8.6724E-05 |
| 10 | -9.8005 | -7.3743E-02 | 2.7326E-02 | -3.2888E-03 | 2.3675E-04 | -5.6286E-05 | 9.382E-06 | -5.026E-07 |
| 11 | -12.909 | -6.0845E-02 | 2.3231E-02 | -7.8839E-03 | 1.7405E-03 | -2.3914E-04 | 1.8924E-05 | -6.4883E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.894 | mm | 0.0156 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.041 | mm | 0.0243 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.634 | mm | 0.0611 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -53.779 | mm | 0.43 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.308 | mm | 0.0185 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.962 | mm | 0.0157 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.535 deg | 3.261 | mm | 0.0652 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, focal lengths of the elements, focal length, number of surfaces.
- **Doubtful value** `f_element3` (calculated -54.2317): printed Table 1 value differs by under 1%
  from what the rounded radii and indices of Table 2 give.
