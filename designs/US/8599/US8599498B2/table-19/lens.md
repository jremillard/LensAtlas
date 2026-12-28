# Miniature camera lens, 5 elements, 5.34 mm, f/3

- lens: US8599498B2/table-19
- source: US8599498B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.34
- f_number: 3
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
taking". It has 5 elements and 10 aspheric surfaces. The focal length is 5.34 mm at f/3, with a half
field of 25.7 degrees.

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
- Half field: 25.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.156092 | 1.043 | 1.544 / 55.9 | element 1, asphere |
| 2 | -18.855175 | 0.084 | air | asphere |
| 3 | 4.004407 | 0.369 | 1.614 / 25.6 | element 2, asphere |
| 4 | 1.388526 | 0.229 | air | asphere |
| 5 | infinity | 0.197 | air | stop |
| 6 | -25 | 1.3 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.752895 | 0.9 | air | asphere |
| 8 | -8.225193 | 0.3 | 1.65 / 21.4 | element 4, asphere |
| 9 | -9.18919 | 0.394 | air | asphere |
| 10 | -1.798193 | 0.743 | 1.53 / 55.8 | element 5, asphere |
| 11 | -24.390244 | 0.405 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.276 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.519139 | 1.38497E-04 | -1.32326E-03 | 1.83723E-05 | -8.30042E-05 | -1.24466E-04 | 0 | 0 |
| 2 | -20 | 8.36856E-03 | 3.20471E-03 | -3.62902E-03 | 1.60997E-03 | -1.89712E-04 | 0 | 0 |
| 3 | -1.15623 | -9.70115E-02 | 5.68621E-02 | -8.11693E-03 | -1.5382E-03 | 5.87386E-04 | 0 | 0 |
| 4 | 0.592508 | -1.2974E-01 | 5.5383E-02 | 1.10545E-01 | -1.95428E-01 | 2.20379E-01 | 0 | 0 |
| 6 | 10.6934 | -2.90364E-02 | -4.84192E-02 | 1.31327E-01 | -2.58616E-01 | 2.13078E-01 | 0 | 0 |
| 7 | -2.03061 | -8.22436E-02 | -1.16345E-02 | -1.33374E-03 | -3.78817E-03 | -9.94329E-04 | 0 | 0 |
| 8 | 2.33948 | -6.91883E-02 | -5.87707E-02 | 4.77885E-02 | -1.71711E-02 | -1.01105E-02 | 5.99492E-03 | 0 |
| 9 | 2.28085 | -4.32134E-02 | -6.48762E-02 | 7.26585E-02 | -4.20878E-02 | 1.189E-02 | -1.22356E-03 | 0 |
| 10 | 0.303263 | -2.50188E-02 | 4.08868E-03 | 1.52666E-02 | -1.40881E-03 | -9.00954E-04 | -1.93865E-04 | 1.63689E-04 |
| 11 | 120.419 | -5.07589E-02 | 1.17212E-02 | -2.10172E-03 | 7.49859E-05 | 2.19369E-05 | 2.22728E-06 | -1.01072E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.34 | mm | 0.0214 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.62 | mm | 0.029 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.66 | mm | 0.0293 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -137.54 | mm | 1.1 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.71 | mm | 0.0297 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
