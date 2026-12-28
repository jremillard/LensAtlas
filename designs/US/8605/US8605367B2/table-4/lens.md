# Miniature camera lens, 5 elements, 1.76 mm, f/2.6

- lens: US8605367B2/table-4
- source: US8605367B2
- example: Table 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.76
- f_number: 2.6
- half_field_deg: 35.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for imaging
pickup". It has 5 elements and 10 aspheric surfaces. The focal length is 1.76 mm at f/2.6, with a
half field of 35.9 degrees.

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
- Half field: 35.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.072 | air | stop |
| 2 | 0.71504 | 0.309 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.53412 | 0.096 | air | asphere |
| 4 | 13.6017 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.79345 | 0.076 | air | asphere |
| 6 | 1.91476 | 0.217 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.79817 | 0.103 | air | asphere |
| 8 | -4.2197 | 0.333 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.4591 | 0.061 | air | asphere |
| 10 | -4.6537 | 0.242 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.49541 | 0.3 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.2 |  |
| 13 | infinity | 0.114 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.390831 | 1.99011E-01 | 4.00621E-02 | 4.05372E+00 | -2.40936E+01 | 0 | 0 | 0 |
| 3 | -0.810621 | -2.1924E-01 | -4.74201E+00 | 1.96129E+01 | -1.42361E+02 | 0 | 0 | 0 |
| 4 | -1 | -8.57474E-01 | -4.50327E+00 | 3.47698E+00 | -4.21379E+01 | -1.24678E+02 | 0 | 0 |
| 5 | 12.0734 | -5.60164E-01 | -1.1676E+00 | 2.3198E+00 | 0 | 0 | 0 | 0 |
| 6 | -17.8209 | -2.44431E-01 | -8.98074E-01 | 4.09306E+00 | 2.43292E-01 | -3.55733E+01 | 0 | 0 |
| 7 | -56.7322 | -2.11372E-01 | -7.92798E-01 | -3.48165E+00 | -1.51847E+00 | 1.63578E+01 | 0 | 0 |
| 8 | 6.82703 | -4.98077E-02 | -7.79685E-01 | 4.17968E+01 | -3.99807E+02 | 1.6924E+03 | -3.76135E+03 | 3.40479E+03 |
| 9 | -3.4179 | -4.97269E-01 | 6.54339E-01 | 1.81022E+01 | -4.59463E+01 | -2.99691E+01 | 1.793E+02 | -1.37145E+02 |
| 10 | 1 | -1.9962E+00 | 7.48071E+00 | -1.81622E+01 | 2.79065E+01 | -2.7495E+01 | 1.56818E+01 | -3.68832E+00 |
| 11 | -6.63375 | -1.2148E+00 | 3.66648E+00 | -8.51217E+00 | 1.27942E+01 | -1.21575E+01 | 6.45074E+00 | -1.44222E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.76 | mm | 0.00704 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.73 | mm | 0.0138 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.2 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.26 | mm | 0.0821 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.92 | mm | 0.00736 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -0.81 | mm | 0.00648 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
