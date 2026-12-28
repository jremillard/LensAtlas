# Miniature camera lens, 5 elements, 1.78 mm, f/2.58

- lens: US8605367B2/table-22
- source: US8605367B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.78
- f_number: 2.58
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for imaging
pickup". It has 5 elements and 10 aspheric surfaces. The focal length is 1.78 mm at f/2.58, with a
half field of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.055 | air | stop |
| 2 | 0.81969 | 0.322 | 1.544 / 55.9 | element 1, asphere |
| 3 | -4.3018 | 0.051 | air | asphere |
| 4 | -19.7412 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.60742 | 0.135 | air | asphere |
| 6 | -41.6667 | 0.18 | 1.544 / 55.9 | element 3, asphere |
| 7 | 9.7943 | 0.084 | air | asphere |
| 8 | -2.60295 | 0.328 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.45668 | 0.052 | air | asphere |
| 10 | -9.3458 | 0.302 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.50933 | 0.3 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.2 |  |
| 13 | infinity | 0.137 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.856088 | 8.36381E-02 | -1.1649E+00 | 3.81952E+00 | -8.76283E+01 | -2.53399E+00 | 0 | 0 |
| 3 | -2.98357 | -8.14247E-01 | -6.72879E+00 | 2.33087E+01 | -9.84435E+01 | 1.56329E+02 | 0 | 0 |
| 4 | -90 | -9.45574E-01 | -4.45859E+00 | 6.26199E+00 | 7.21687E+01 | 4.80669E+00 | 0 | 0 |
| 5 | 1 | -1.67166E-01 | -1.82992E+00 | 1.24372E+01 | -2.15819E+01 | 4.78919E+01 | 0 | 0 |
| 6 | -1 | -8.85519E-01 | -7.67036E-01 | 6.3163E+00 | -4.68362E+00 | -1.56873E+01 | 0 | 0 |
| 7 | -2.46493 | -6.29073E-01 | -5.39209E-01 | -1.53076E-01 | 5.75679E+00 | 2.0713E+01 | 0 | 0 |
| 8 | 18.0048 | 2.51642E-01 | -7.00428E-01 | 4.19249E+01 | -3.89287E+02 | 1.70638E+03 | -3.77773E+03 | 3.34556E+03 |
| 9 | -2.95795 | -4.4631E-01 | 1.36385E+00 | 1.84093E+01 | -4.66376E+01 | -3.1336E+01 | 1.78128E+02 | -1.36712E+02 |
| 10 | -90 | -1.77114E+00 | 7.61051E+00 | -1.8083E+01 | 2.80449E+01 | -2.74345E+01 | 1.5419E+01 | -4.10329E+00 |
| 11 | -6.15244 | -1.19397E+00 | 3.68314E+00 | -8.42979E+00 | 1.27384E+01 | -1.21457E+01 | 6.4851E+00 | -1.46883E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.78 | mm | 0.00712 | printed | TABLE-US-00022 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.29 | mm | 0.0103 | printed | TABLE-US-00022 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.31 | mm | 0.0185 | printed | TABLE-US-00022 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.56 | mm | 0.116 | printed | TABLE-US-00022 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.97 | mm | 0.00776 | printed | TABLE-US-00022 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.88 | mm | 0.00704 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
