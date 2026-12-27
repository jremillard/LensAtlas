# Miniature camera lens, 5 elements, 3.893 mm

- lens: US10775587B2/table-2
- source: US10775587B2
- example: Table 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.893
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Communication Technologies (Changzhou) Co., Ltd. from the patent
"Camera optical lens". It has 5 elements and 10 aspheric surfaces. The focal length is 3.893 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.369 | 0.651 | 1.5441 / 56.12 | element 1, asphere |
| 2 | 6.505 | 0.088 | air | asphere |
| 3 | -55.344 | 0.215 | 1.847 / 23.8 | element 2, asphere |
| 4 | 7.397 | 0.435 | air | asphere |
| 5 | -8.382 | 0.255 | 2.024 / 20.41 | element 3, asphere |
| 6 | -10.024 | 0.412 | air | asphere |
| 7 | -6.086 | 0.718 | 1.5441 / 56.12 | element 4, asphere |
| 8 | -1.087 | 0.336 | air | asphere |
| 9 | -2.583 | 0.377 | 1.5352 / 56.12 | element 5, asphere |
| 10 | 1.87 | 0.363 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.544 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.016377 | -7.4167E-03 | 7.1564E-02 | -1.9975E-01 | 3.4608E-01 | -3.8271E-01 | 2.5458E-01 | -8.1415E-02 |
| 2 | -70.014 | 6.2432E-03 | -1.5746E-01 | 6.461E-01 | -1.371E+00 | 1.6516E+00 | -1.0795E+00 | 2.9112E-01 |
| 3 | 99.005 | -9.9664E-03 | 1.0464E-01 | -2.787E-02 | -6.2843E-02 | 6.7391E-02 | -8.9385E-03 | -1.6333E-03 |
| 4 | 31.155 | -1.5741E-02 | 6.6423E-01 | -3.185E+00 | 9.8108E+00 | -1.7071E+01 | 1.5582E+01 | -5.7877E+00 |
| 5 | 87.074 | -1.7794E-01 | 3.3579E-01 | -1.7536E+00 | 5.5376E+00 | -1.0168E+01 | 9.8691E+00 | -3.8933E+00 |
| 6 | 7.8801 | -1.3753E-01 | 3.7414E-03 | 1.5635E-01 | -3.9659E-01 | 4.2934E-01 | -1.8481E-01 | 1.9001E-02 |
| 7 | 7.3876 | -7.7688E-02 | 6.8501E-02 | -7.5199E-02 | 6.1766E-02 | -2.4337E-02 | 4.3987E-03 | -3.0737E-04 |
| 8 | -0.85912 | 1.5242E-01 | -1.3689E-01 | 1.0527E-01 | -4.3231E-02 | 1.071E-02 | -1.535E-03 | 8.6724E-05 |
| 9 | -9.8005 | -7.3743E-02 | 2.7326E-02 | -3.2888E-03 | 2.3675E-04 | -5.6286E-05 | 9.382E-06 | -5.026E-07 |
| 10 | -12.909 | -6.0845E-02 | 2.3231E-02 | -7.8839E-03 | 1.7405E-03 | -2.3914E-04 | 1.8924E-05 | -6.4883E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.893 | mm | 0.0156 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.047 | mm | 0.0244 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.619 | mm | 0.061 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -52.99 | mm | 0.424 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.302 | mm | 0.0184 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.964 | mm | 0.0157 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these:
  `f_element2` (calculated -7.69147), `f_element3` (calculated -54.2317). The patent means something
  else, or the number was misread.
