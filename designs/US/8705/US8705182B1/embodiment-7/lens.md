# Miniature camera lens, 5 elements, 3.66 mm, f/2.87

- lens: US8705182B1/embodiment-7
- source: US8705182B1
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.87
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Photographing lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.66 mm at f/2.87, with a half field
of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.16 | air | stop |
| 2 | 1.343 | 0.351 | 1.514 / 56.8 | element 1, asphere |
| 3 | 4.382 | 0.095 | air | asphere |
| 4 | 62.994 | 0.23 | 1.634 / 23.8 | element 2, asphere |
| 5 | 9.389 | 0.421 | air | asphere |
| 6 | 63.793 | 0.265 | 1.634 / 23.8 | element 3, asphere |
| 7 | 6.131 | 0.233 | air | asphere |
| 8 | -7.657 | 0.788 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.202 | 0.804 | air | asphere |
| 10 | -2.094 | 0.25 | 1.514 / 56.8 | element 5, asphere |
| 11 | 2.789 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.274 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.4146 | 1.3792E-01 | -3.7792E-02 | 2.5388E-01 | -8.1904E-01 | 1.2744E+00 | -9.3645E-01 |
| 3 | -45.318 | -6.8726E-02 | 1.1917E-02 | -1.3162E-01 | 3.7295E-01 | 5.3106E-02 | -7.9435E-01 |
| 4 | 100 | -1.7332E-01 | 1.9642E-01 | 5.2482E-01 | -1.5201E+00 | 2.2152E+00 | -1.4979E+00 |
| 5 | -27.973 | -6.09E-02 | 3.0959E-01 | 6.18E-02 | 1.399E-01 | -5.4178E-01 | 4.3818E-01 |
| 6 | 100 | -3.0336E-01 | 1.1491E-01 | -1.1063E-01 | 4.1011E-01 | -2.5858E-01 | 0 |
| 7 | -100 | -1.5856E-01 | 3.5488E-02 | -1.4851E-02 | 8.9575E-02 | -4.145E-02 | 0 |
| 8 | 30.721 | 2.8055E-02 | 5.5687E-02 | -1.363E-01 | 1.368E-01 | -6.2747E-02 | 1.1303E-02 |
| 9 | -3.9034 | -1.336E-01 | 1.424E-01 | -8.6591E-02 | 3.2595E-02 | -5.9036E-03 | 2.207E-04 |
| 10 | -6.9643 | -3.4344E-02 | -3.6362E-02 | 2.3116E-02 | -7.2444E-03 | 1.0792E-03 | -2.3849E-05 |
| 11 | -1.3588 | -9.0541E-02 | 2.5912E-02 | -6.924E-03 | 1.2763E-03 | -1.469E-04 | 7.7306E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.43 | mm | 0.139 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.72 | mm | 0.0858 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
