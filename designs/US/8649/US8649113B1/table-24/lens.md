# Miniature camera lens, 5 elements, 1.94 mm, f/2

- lens: US8649113B1/table-24
- source: US8649113B1
- example: Table 24, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.94
- f_number: 2
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.94 mm at f/2, with a half
field of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.101 | 0.22 | 1.64 / 23.3 | element 1, asphere |
| 2 | 0.791 | 0.103 | air | asphere |
| 3 | infinity | -0.053 | air | stop |
| 4 | 0.79 | 0.4 | 1.544 / 55.9 | element 2, asphere |
| 5 | 4.847 | 0.041 | air | asphere |
| 6 | 6.275 | 0.22 | 1.64 / 23.3 | element 3, asphere |
| 7 | 1.955 | 0.068 | air | asphere |
| 8 | 10.824 | 0.931 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.522 | 0.03 | air | asphere |
| 10 | 1.896 | 0.262 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.405 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.181 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -5.5775 | 2.1409E-01 | 1.0005E+00 | -2.8209E+00 | 4.5383E+00 | -7.5683E-01 | 0 | 0 |
| 2 | -8.1818 | 2.0444E-01 | -1.8234E-01 | 7.7621E+00 | -4.8489E+01 | 9.9756E+01 | 0 | 0 |
| 4 | -7.3717 | 4.873E-02 | 2.4655E-01 | -4.9591E+00 | 4.0093E+00 | 0 | 0 | 0 |
| 5 | -30 | -1.1703E+00 | -1.2496E+00 | -3.1658E+00 | 1.7689E+01 | 0 | 0 | 0 |
| 6 | -29.302 | -1.8485E+00 | 2.5335E+00 | -2.4613E+01 | 1.0172E+02 | -1.1523E+02 | 0 | 0 |
| 7 | 2.8286 | -7.869E-01 | 8.1869E-01 | -8.704E-01 | -2.0535E+00 | 1.4156E-06 | 0 | 0 |
| 8 | -30 | 1.5698E-01 | -1.6331E+00 | 7.1382E+00 | -2.2028E+01 | 3.6842E+01 | -3.8397E+01 | 1.6931E+01 |
| 9 | -4.0754 | -3.9652E-01 | 7.4336E-02 | 1.3546E+00 | -2.1201E+00 | 8.2077E-01 | 3.9664E+00 | -3.817E+00 |
| 10 | -2.1149 | -1.2961E+00 | 1.5591E+00 | -1.6505E+00 | 1.5645E+00 | -7.9119E-01 | 2.0834E-01 | -5.805E-02 |
| 11 | -4.05 | -6.1402E-01 | 9.0503E-01 | -1.0502E+00 | 7.6839E-01 | -3.4467E-01 | 8.7164E-02 | -9.7253E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.94 | mm | 0.00776 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.08 | mm | 0.0486 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.68 | mm | 0.0134 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.53 | mm | 0.0362 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.94 | mm | 0.00752 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.03 | mm | 0.00824 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
