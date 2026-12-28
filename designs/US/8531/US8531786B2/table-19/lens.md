# Miniature camera lens, 5 elements, 2.96 mm, f/2.8

- lens: US8531786B2/table-19
- source: US8531786B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 2.8
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical system for imaging pickup".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.96 mm at f/2.8, with a half field
of 36.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.5164 | 0.4 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.10114 | -0.045 | air | asphere |
| 3 | infinity | 0.277 | air | stop |
| 4 | 9.5299 | 0.29 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.86712 | 0.267 | air | asphere |
| 6 | 4.3095 | 0.411 | 1.543 / 56.5 | element 3, asphere |
| 7 | -222.0058 | 0.368 | air | asphere |
| 8 | -3.0267 | 0.69 | 1.514 / 56.8 | element 4, asphere |
| 9 | -0.72327 | 0.13 | air | asphere |
| 10 | 3.7169 | 0.44 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.66909 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.181 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 47.9685 | -1.64173E-01 | -5.43124E-02 | -3.54434E-01 | 7.95098E-02 | 1.03152E+00 | -1.97355E+00 |
| 2 | -6.66867 | -7.91033E-02 | -1.52212E-01 | -5.85099E-02 | 1.82446E-01 | 2.81019E-01 | -1.04946E+00 |
| 4 | 3 | 1.0253E-01 | -2.63808E-01 | 3.43161E-01 | 3.53869E-01 | -2.32687E+00 | 2.63142E+00 |
| 5 | -4.30281 | 3.20005E-02 | -5.90405E-02 | 1.31413E-01 | -2.11324E-01 | 6.34594E-02 | 1.1752E-01 |
| 6 | -8.58192 | -1.20354E-01 | -5.01619E-02 | 2.50253E-01 | -2.5592E-01 | 1.19385E-01 | 0 |
| 7 | -20 | -9.17196E-02 | -9.95546E-02 | 1.37767E-01 | -7.45911E-02 | 2.56752E-02 | 0 |
| 8 | 4.45444 | 4.46124E-02 | 6.65981E-02 | -2.15742E-01 | 3.07424E-01 | -1.70631E-01 | 3.58601E-02 |
| 9 | -3.42382 | -1.26749E-01 | 1.3366E-01 | -1.0766E-01 | 7.40354E-02 | -1.60621E-02 | 5.52373E-05 |
| 10 | -1 | -1.4438E-01 | 1.64936E-03 | 2.14288E-02 | -7.18107E-03 | -1.31822E-03 | 7.22255E-04 |
| 11 | -4.3564 | -9.41956E-02 | 3.59961E-02 | -1.13323E-02 | 1.85296E-03 | -1.79998E-04 | 7.01791E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.85 | mm | 0.0228 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.63 | mm | 0.029 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.78 | mm | 0.0622 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.68 | mm | 0.0134 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.62 | mm | 0.013 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
