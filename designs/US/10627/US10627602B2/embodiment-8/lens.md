# Miniature camera lens, 6 elements, 4.05 mm, f/2.5

- lens: US10627602B2/embodiment-8
- source: US10627602B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 2.5
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing apparatus and electronic device". It has 6 elements and 12 aspheric
surfaces. The focal length is 4.05 mm at f/2.5, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.122 | 0.674 | 1.544 / 55.9 | element 1, asphere |
| 2 | -43.471 | 0.031 | air | asphere |
| 3 | -28.82 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 4 | 25.083 | 0.2 | air | asphere |
| 5 | infinity | 0.495 | air | stop |
| 6 | 6.668 | 0.252 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.581 | 0.281 | air | asphere |
| 8 | -2.643 | 0.385 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.494 | 0.031 | air | asphere |
| 10 | 1.726 | 0.519 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.753 | 0.65 | air | asphere |
| 12 | 3.089 | 0.526 | 1.639 / 23.5 | element 6, asphere |
| 13 | 1.847 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.165 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.70129 | -7.9981E-03 | -8.0566E-03 | -9.2931E-03 | 2.1763E-02 | -2.2931E-02 | 6.4086E-03 | 0 |
| 2 | -11.205 | -3.0247E-01 | 7.1732E-01 | -9.794E-01 | 7.452E-01 | -2.988E-01 | 4.9305E-02 | 0 |
| 3 | 90 | -3.1E-01 | 8.0721E-01 | -1.2003E+00 | 1.0022E+00 | -4.3139E-01 | 7.6382E-02 | 0 |
| 4 | -90 | -9.1029E-02 | 1.7385E-01 | -3.1873E-01 | 2.8657E-01 | -8.6901E-02 | 0 | 0 |
| 6 | 14.342 | -1.7389E-01 | -4.1668E-02 | 7.3999E-02 | -1.4044E-02 | 0 | 0 | 0 |
| 7 | 3.727 | -1.1155E-01 | -8.9713E-02 | 9.185E-02 | -8.355E-02 | 5.0048E-02 | 0 | 0 |
| 8 | -9.7068 | 1.6449E-01 | -1.624E-01 | 6.6226E-02 | -8.0463E-02 | 3.2558E-02 | 0 | 0 |
| 9 | -6.0997 | -2.1474E-02 | 5.7743E-02 | -6.2398E-04 | -7.0983E-02 | 4.7467E-02 | -9.2918E-03 | 0 |
| 10 | -8.3928 | -7.4489E-02 | -3.4598E-02 | 5.5892E-02 | -4.7757E-02 | 1.7683E-02 | -2.2166E-03 | 0 |
| 11 | -1.1923 | -1.7757E-01 | 7.5968E-02 | -3.8184E-02 | 1.3288E-02 | -3.081E-03 | 3.4172E-04 | -6.163E-06 |
| 12 | -0.034158 | -2.1777E-01 | 1.2061E-01 | -5.9981E-02 | 2.3698E-02 | -6.1277E-03 | 8.6324E-04 | -4.9608E-05 |
| 13 | -7.8018 | -9.6614E-02 | 4.7908E-02 | -2.0474E-02 | 6.0972E-03 | -1.0703E-03 | 9.7679E-05 | -3.5773E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0162 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.74 | mm | 0.0299 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.29 | mm | 0.162 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -28.12 | mm | 0.225 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 42.68 | mm | 0.341 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 26.54 | mm | 0.212 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.61 | mm | 0.0689 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14, A16 of surfaces 6, 7,
  8, 9, 10, 11, 12, 13 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
