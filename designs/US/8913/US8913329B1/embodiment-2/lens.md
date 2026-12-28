# Miniature camera lens, 5 elements, 2.95 mm, f/1.8

- lens: US8913329B1/embodiment-2
- source: US8913329B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 1.8
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.95 mm at f/1.8, with a half field of 36.5
degrees.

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
| 1 | 1.375 | 0.495 | 1.544 / 55.9 | element 1, asphere |
| 2 | 7.206 | 0.07 | air | asphere |
| 3 | infinity | 0.13 | air | stop |
| 4 | -4.575 | 0.25 | 1.514 / 56.8 | element 2, asphere |
| 5 | -5.396 | -0.027 | air | asphere |
| 6 | infinity | 0.208 | air |  |
| 7 | 3.928 | 0.25 | 1.64 / 23.3 | element 3, asphere |
| 8 | 2.516 | 0.243 | air | asphere |
| 9 | -1.389 | 0.56 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.7 | 0.291 | air | asphere |
| 11 | 5.015 | 0.32 | 1.544 / 55.9 | element 5, asphere |
| 12 | 0.939 | 0.22 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.574 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.115 | 4.5299E-01 | -7.2019E-01 | 8.6906E-01 | -5.4858E-01 | -1.3081E-01 | 1.5632E-01 | 0 |
| 2 | 12.016 | -8.8851E-03 | -3.6764E-02 | -4.8884E-01 | 1.6328E+00 | -2.4191E+00 | 1.4373E+00 | 0 |
| 4 | -67.878 | 7.0391E-02 | -2.0308E-01 | 8.043E-01 | -1.8949E+00 | 4.5714E+00 | -3.2282E+00 | 0 |
| 5 | 45.244 | -1.8098E-02 | -3.2462E-01 | 1.2177E+00 | -9.6576E-01 | 1.6192E+00 | -1.2809E+00 | 0 |
| 7 | 6.7395 | -9.267E-01 | 2.0067E+00 | -1.1553E+01 | 2.5306E+01 | -1.8833E+01 | 0 | 0 |
| 8 | -5.2842 | -1.6544E-01 | -1.2877E+00 | 6.2622E+00 | -1.8673E+01 | 3.1054E+01 | -2.637E+01 | 8.8879E+00 |
| 9 | -18.655 | -4.6869E-01 | 1.7364E+00 | -2.6645E+00 | 1.0905E+00 | 1.1299E+00 | -9.2425E-01 | 0 |
| 10 | -3.0435 | -4.4107E-01 | 8.5297E-01 | -1.5773E+00 | 1.9889E+00 | -1.0666E+00 | 1.8489E-01 | 0 |
| 11 | -32.928 | -2.8149E-01 | 2.2641E-01 | -1.7408E-01 | 8.495E-02 | -1.9609E-02 | 1.6648E-03 | 0 |
| 12 | -6.4036 | -2.2058E-01 | 1.8051E-01 | -1.2289E-01 | 4.9276E-02 | -1.0773E-02 | 9.801E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.03 | mm | 0.0242 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -65.32 | mm | 0.523 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.75 | mm | 0.094 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.02 | mm | 0.0162 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.18 | mm | 0.0174 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
