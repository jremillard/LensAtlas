# Miniature camera lens, 5 elements, 3.02 mm, f/2.95

- lens: US8649115B2/embodiment-7
- source: US8649115B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.02
- f_number: 2.95
- half_field_deg: 42.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.02 mm at f/2.95, with a half field
of 42.3 degrees.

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
- Half field: 42.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 3.702 | 0.59 | 1.535 / 56.3 | element 1, asphere |
| 3 | -1.919 | 0.404 | air | asphere |
| 4 | -1.386 | 0.24 | 1.633 / 23.4 | element 2, asphere |
| 5 | -8.025 | 0.07 | air | asphere |
| 6 | -4.29 | 0.24 | 1.65 / 21.4 | element 3, asphere |
| 7 | -3.408 | 0.104 | air | asphere |
| 8 | -2.328 | 0.6 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.785 | 0.447 | air | asphere |
| 10 | 3.476 | 0.35 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.916 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.353 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -34.783 | -6.5018E-02 | -2.5112E-01 | -2.3628E-02 | -6.6835E-01 | 3.3207E-02 | -7.8812E-02 |
| 3 | -5.2423 | -3.2485E-01 | -1.3937E-01 | 1.7555E-01 | -1.142E-01 | -2.945E-01 | 1.4813E-01 |
| 4 | -1.2833 | -4.2437E-01 | -1.83E-01 | 1.1049E+00 | -1.3283E+00 | 1.2851E+00 | -3.2518E-01 |
| 5 | -12.922 | -1.4292E-01 | -4.6335E-01 | 5.469E-01 | -6.159E-01 | 2.195E-01 | 1.74E-01 |
| 6 | -50 | -7.5976E-02 | -1.6007E-01 | -1.9064E-01 | 4.2981E-01 | -2.3125E-01 | 0 |
| 7 | -1.0449 | 1.6108E-02 | -7.3457E-02 | 1.4422E-01 | -4.9659E-02 | -1.5769E-02 | 0 |
| 8 | 2.4968 | 1.1374E-01 | 1.0007E-01 | -2.4636E-01 | 2.7039E-01 | -1.3323E-01 | 3.0163E-02 |
| 9 | -2.6593 | -1.8035E-01 | 2.5676E-01 | -1.5141E-01 | 6.2621E-02 | -1.5146E-04 | -4.1236E-03 |
| 10 | -3.2353 | -6.5796E-02 | 1.1605E-02 | 1.1083E-04 | -3.6823E-05 | -5.0643E-05 | 6.2244E-06 |
| 11 | -4.4179 | -7.1162E-02 | 2.7415E-02 | -9.1887E-03 | 1.9153E-03 | -2.0725E-04 | 8.7059E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.02 | mm | 0.0121 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.45 | mm | 0.0196 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.69 | mm | 0.0215 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 23.05 | mm | 0.184 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.95 | mm | 0.0156 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.45 | mm | 0.0196 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
