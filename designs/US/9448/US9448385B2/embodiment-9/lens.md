# Miniature camera lens, 6 elements, 3.91 mm, f/2.2

- lens: US9448385B2/embodiment-9
- source: US9448385B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.91
- f_number: 2.2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 3.91 mm at f/2.2, with a half field
of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.277 | air | stop |
| 2 | 1.493 | 0.479 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.347 | 0.09 | air | asphere |
| 4 | -6.695 | 0.235 | 1.607 / 26.6 | element 2, asphere |
| 5 | 10.538 | 0.357 | air | asphere |
| 6 | 3.917 | 0.311 | 1.583 / 30.2 | element 3, asphere |
| 7 | 2.585 | 0.21 | air | asphere |
| 8 | 83.333 | 0.742 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.009 | 0.358 | air | asphere |
| 10 | 6.442 | 0.354 | 1.633 / 23.4 | element 5, asphere |
| 11 | 3.672 | 0.544 | air | asphere |
| 12 | -8.818 | 0.4 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.983 | 0.3 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.247 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1477 | -1.5325E-02 | 7.8694E-02 | -2.4302E-01 | 3.289E-01 | -1.9405E-01 | 0 | 0 |
| 3 | 13.433 | -4.3799E-02 | -1.4478E-01 | 6.8445E-01 | -1.1024E+00 | 8.0414E-01 | -2.3146E-01 | 0 |
| 4 | -59.739 | -3.0456E-02 | -7.7719E-03 | 7.1369E-01 | -1.4779E+00 | 1.289E+00 | -3.814E-01 | 0 |
| 5 | 33.474 | 1.7778E-02 | 8.8082E-02 | 2.0501E-01 | -4.8811E-01 | 3.5676E-01 | 7.822E-04 | 0 |
| 6 | -33.645 | -2.9562E-01 | 5.3532E-01 | -2.5669E+00 | 6.8118E+00 | -1.0414E+01 | 8.2898E+00 | -2.6002E+00 |
| 7 | -9.7398 | -1.8707E-01 | 2.4762E-01 | -8.6361E-01 | 1.6646E+00 | -1.8457E+00 | 1.0625E+00 | -2.3561E-01 |
| 8 | -60 | 1.7382E-02 | 8.1688E-02 | -1.0614E-01 | 4.789E-02 | -7.4604E-03 | 0 | 0 |
| 9 | -1.061 | 2.1469E-02 | -3.8834E-03 | 5.1132E-03 | 5.5093E-02 | -5.4962E-02 | 1.893E-02 | -2.2901E-03 |
| 10 | -4.7989 | -1.1068E-01 | 4.463E-02 | -3.2435E-02 | 7.283E-03 | -3.0909E-04 | 0 | 0 |
| 11 | -50.293 | -5.6704E-02 | -4.0056E-03 | 8.9877E-03 | -1.0115E-02 | 4.5519E-03 | -8.7064E-04 | 6.328E-05 |
| 12 | -3.8905 | -3.0716E-01 | 1.6785E-01 | -5.7073E-02 | 1.5238E-02 | -2.7835E-03 | 2.9442E-04 | -1.4911E-05 |
| 13 | -8.5047 | -1.7772E-01 | 9.5047E-02 | -4.0463E-02 | 1.2562E-02 | -2.471E-03 | 2.6598E-04 | -1.1842E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.91 | mm | 0.0156 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.07 | mm | 0.0246 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.71 | mm | 0.0537 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.26 | mm | 0.114 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.62 | mm | 0.029 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -14.2 | mm | 0.114 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.12 | mm | 0.033 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
