# Wide-angle lens, 6 elements, 1.802 mm, f/2.44

- lens: US10641998B2/table-1
- source: US10641998B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.802
- f_number: 2.44
- half_field_deg: 59.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 1.802 mm at f/2.44, with a half
field of 59.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.97342 | 0.302 | 1.5439 / 55.95 | element 1, asphere |
| 2 | 3.91658 | 0.179 | air | asphere |
| 3 | -6.32885 | 0.359 | 1.5439 / 55.95 | element 2, asphere |
| 4 | -3.67959 | 0 | air | asphere |
| 5 | infinity | 0.046 | air | stop in the patent, stop |
| 6 | -14.7778 | 0.422 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -2.34626 | 0.07 | air | 6 in the patent, asphere |
| 8 | 2.38572 | 0.237 | 1.6614 / 20.41 | 7 in the patent, element 4, asphere |
| 9 | 2.14919 | 0.097 | air | 8 in the patent, asphere |
| 10 | -8.45484 | 1.121 | 1.5439 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -0.61894 | 0.054 | air | 10 in the patent, asphere |
| 12 | 1.35363 | 0.348 | 1.6355 / 23.97 | 11 in the patent, element 6, asphere |
| 13 | 0.49402 | 0.54 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.368 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 165.53 | 2.4327E-01 | -1.1902E-01 | -2.8224E-02 | 1.2087E-01 | -2.3424E-01 | 1.8854E-01 | -7.4686E-02 |
| 2 | 21.13 | 3.4568E-01 | 2.1109E-01 | -2.1723E+00 | 4.7395E+00 | -7.7415E+00 | 2.6019E+00 | 2.6833E+00 |
| 3 | -41.155 | 3.7906E-02 | -1.2969E-01 | -9.3862E-03 | 2.9397E-01 | 1.7041E+00 | 2.8667E+00 | -1.5802E+01 |
| 4 | -59.393 | 3.4527E-02 | 2.0354E-01 | -7.7667E-01 | 7.6443E+00 | 1.0303E+02 | 4.311E+02 | -4.8231E+03 |
| 6 | 0 | -5.263E-03 | -6.7852E-01 | 1.2107E+00 | 3.4524E+00 | -2.6895E+01 | -7.6426E+01 | 1.3235E+03 |
| 7 | 6.5938 | -1.2846E+00 | 4.4862E+00 | -1.531E+01 | 2.929E+01 | -2.1878E+01 | 2.8964E+00 | -1.9982E+01 |
| 8 | 5.3536 | -1.4957E+00 | 3.5717E+00 | -1.064E+01 | 2.055E+01 | -1.7672E+01 | 4.6277E+00 | -1.5021E+00 |
| 9 | -17.053 | -1.2619E-01 | -5.8212E-01 | 2.4934E+00 | -5.2294E+00 | 5.1076E+00 | -1.7573E+00 | -1.4922E-02 |
| 10 | 35.466 | 2.9688E-01 | -6.8776E-01 | 1.8483E+00 | -3.5097E+00 | 3.3235E+00 | -1.1802E+00 | 8.4335E-03 |
| 11 | -1.9882 | 1.8926E-01 | -9.8452E-01 | 1.8645E+00 | -2.1037E+00 | 1.3614E+00 | -3.7056E-01 | 8.1927E-03 |
| 12 | -23.459 | -3.9768E-02 | -6.7189E-01 | 1.1661E+00 | -1.0942E+00 | 5.3948E-01 | -1.3197E-01 | 1.3893E-02 |
| 13 | -3.8018 | -2.3168E-01 | 1.4071E-01 | -4.0611E-02 | -1.1577E-02 | 1.2317E-02 | -3.5227E-03 | 3.6035E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.802 | mm | 0.00721 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.846 | mm | 0.0788 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.425 | mm | 0.123 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.067 | mm | 0.0405 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -54.526 | mm | 0.436 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.169 | mm | 0.00935 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.453 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.7 deg | 2.285 | mm | 0.0457 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, number of surfaces.
