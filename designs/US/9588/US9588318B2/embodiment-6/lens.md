# Miniature camera lens, 6 elements, 4.65 mm, f/2.06

- lens: US9588318B2/embodiment-6
- source: US9588318B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 2.06
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and portable device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.65 mm at f/2.06, with a half field of 39.8 degrees.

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
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.432 | air | stop |
| 2 | 1.727 | 0.603 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.524 | 0.072 | air | asphere |
| 4 | 4.109 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.311 | 0.294 | air | asphere |
| 6 | 8.878 | 0.522 | 1.544 / 55.9 | element 3, asphere |
| 7 | -25.904 | 0.498 | air | asphere |
| 8 | -17.457 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 9 | 27.658 | 0.188 | air | asphere |
| 10 | 4.842 | 0.569 | 1.639 / 23.5 | element 5, asphere |
| 11 | 4.857 | 0.296 | air | asphere |
| 12 | 2.63 | 0.812 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.835 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.308 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.60874 | -9.5049E-03 | -2.1945E-02 | 4.686E-02 | -7.0167E-02 | 4.8758E-02 | -1.4041E-02 | 0 |
| 3 | -37.106 | -1.1616E-01 | 2.5721E-01 | -3.2569E-01 | 2.6615E-01 | -1.2115E-01 | 2.1429E-02 | 0 |
| 4 | -29.156 | -1.7085E-01 | 3.5295E-01 | -4.2305E-01 | 3.3683E-01 | -1.5593E-01 | 2.9114E-02 | 0 |
| 5 | -19.144 | 6.6138E-02 | -6.053E-02 | 1.8616E-01 | -2.5251E-01 | 1.7905E-01 | -4.561E-02 | 0 |
| 6 | -1 | -5.0124E-02 | 1.4389E-01 | -5.0766E-01 | 1E+00 | -1.0939E+00 | 6.2593E-01 | -1.4105E-01 |
| 7 | 5 | -1.5456E-02 | -5.8208E-02 | 2.0659E-01 | -4.2646E-01 | 4.6221E-01 | -2.5474E-01 | 5.788E-02 |
| 8 | -5.9535 | -3.6137E-02 | 8.7364E-03 | -3.1274E-02 | 2.0951E-02 | -5.8326E-03 | -1.0402E-03 | 0 |
| 9 | -7.8321 | -1.0471E-02 | -7.5853E-02 | 6.786E-02 | -3.0388E-02 | 7.2835E-03 | -7.2649E-04 | 0 |
| 10 | -59.144 | 8.5717E-02 | -1.4858E-01 | 9.1199E-02 | -3.5229E-02 | 7.3442E-03 | -6.0576E-04 | 0 |
| 11 | -83.644 | 2.2625E-02 | -4.1223E-02 | 1.7061E-02 | -4.2401E-03 | 5.6556E-04 | -3.0575E-05 | 0 |
| 12 | -1.7136 | -2.1031E-01 | 6.5758E-02 | -1.16E-02 | 1.5079E-03 | -1.5284E-04 | 1.0179E-05 | -3.0677E-07 |
| 13 | -2.8741 | -1.1931E-01 | 4.1872E-02 | -1.1217E-02 | 1.9721E-03 | -2.0875E-04 | 1.2091E-05 | -2.9398E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.97 | mm | 0.0318 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.74 | mm | 0.0699 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.22 | mm | 0.0978 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -16.7 | mm | 0.134 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 155.79 | mm | 1.25 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -17.43 | mm | 0.139 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
