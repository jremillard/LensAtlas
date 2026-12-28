# Miniature camera lens, 5 elements, 8.83 mm, f/2.82

- lens: US10175458B2/embodiment-8
- source: US10175458B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.83
- f_number: 2.82
- half_field_deg: 15.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 8.83 mm at f/2.82, with a half field of 15.7 degrees.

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
- Half field: 15.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.555 | air | stop |
| 2 | 2.136 | 1.075 | 1.545 / 56.1 | element 1, asphere |
| 3 | -10.895 | 0.084 | air | asphere |
| 4 | -3.033 | 0.355 | 1.639 / 23.3 | element 2, asphere |
| 5 | 2.255 | 0.111 | air | asphere |
| 6 | 1.617 | 0.898 | 1.66 / 20.4 | element 3, asphere |
| 7 | 8.356 | 0.379 | air | asphere |
| 8 | -1.817 | 0.35 | 1.639 / 23.3 | element 4, asphere |
| 9 | -2.488 | 0.344 | air | asphere |
| 10 | -28.665 | 0.514 | 1.544 / 56 | element 5, asphere |
| 11 | -200 | 3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 1.432 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.020528 | -8.7993E-03 | -4.6072E-05 | -1.3934E-03 | 2.555E-04 | -1.5166E-04 | 0 |
| 3 | 10.434 | 1.5432E-02 | 6.2667E-02 | -9.3342E-02 | 5.1031E-02 | -1.3238E-02 | 1.3631E-03 |
| 4 | -0.2348 | 1.9414E-01 | -1.1315E-01 | 2.9973E-02 | 3.0548E-04 | -2.2009E-03 | 3.9534E-04 |
| 5 | -0.29718 | -2.9079E-03 | 1.7896E-01 | -3.7379E-01 | 3.4535E-01 | -1.4606E-01 | 2.2411E-02 |
| 6 | -0.18572 | -1.9104E-01 | 2.7912E-01 | -3.6288E-01 | 2.6191E-01 | -8.7966E-02 | 1.0371E-02 |
| 7 | 8.7135 | -5.7164E-02 | 6.6398E-02 | -5.5562E-02 | -1.8819E-02 | 4.7549E-02 | -1.5576E-02 |
| 8 | -0.21694 | 1.1527E-01 | 1.4243E-01 | -2.4169E-01 | 1.2417E-01 | -4.0644E-03 | -1.1066E-02 |
| 9 | -0.57329 | 1.0059E-01 | 1.1973E-01 | -1.5515E-01 | 7.0816E-02 | -2.1504E-03 | -3.7241E-03 |
| 10 | 22.602 | -1.1476E-01 | 5.2411E-02 | -4.7973E-02 | 2.1339E-02 | -6.1352E-03 | 2.4853E-03 |
| 11 | -90 | -9.2745E-02 | 2.5361E-02 | -9.2753E-03 | -2.6999E-03 | 3.1453E-03 | -7.7407E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.83 | mm | 0.0353 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.38 | mm | 0.027 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.97 | mm | 0.0158 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.89 | mm | 0.0231 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.23 | mm | 0.106 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -61.57 | mm | 0.493 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
