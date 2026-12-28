# Miniature camera lens, 5 elements, 1.92 mm, f/2

- lens: US8649113B1/table-18
- source: US8649113B1
- example: Table 18, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.92
- f_number: 2
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.92 mm at f/2, with a half
field of 38.4 degrees.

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
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.501 | 0.222 | 1.64 / 23.3 | element 1, asphere |
| 2 | 1.156 | 0.104 | air | asphere |
| 3 | infinity | -0.054 | air | stop |
| 4 | 0.937 | 0.447 | 1.542 / 62.9 | element 2, asphere |
| 5 | -5.02 | 0.202 | air | asphere |
| 6 | -1.419 | 0.222 | 1.64 / 23.3 | element 3, asphere |
| 7 | -15.048 | 0.053 | air | asphere |
| 8 | -3.658 | 0.645 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.539 | 0.03 | air | asphere |
| 10 | 1.857 | 0.366 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.473 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.165 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.4556 | 1.2126E-02 | 4.0015E-01 | -2.0946E+00 | 3.4613E+00 | -7.5684E-01 | 0 | 0 |
| 2 | -11.381 | 2.949E-02 | -5.7583E-01 | 8.8588E+00 | -4.571E+01 | 9.9756E+01 | 0 | 0 |
| 4 | -6.2902 | 7.4625E-02 | 5.6077E-01 | -3.13E+00 | 3.9237E+00 | 0 | 0 | 0 |
| 5 | 2.7627 | -5.9573E-01 | -7.8982E-01 | -2.5487E+00 | 5.514E+00 | 0 | 0 | 0 |
| 6 | -7.3732 | -1.9015E+00 | 2.3422E+00 | -2.3528E+01 | 1.0045E+02 | -1.1523E+02 | 0 | 0 |
| 7 | 3 | -9.0697E-01 | 9.1558E-01 | -2.9475E-01 | 0 | 0 | 0 | 0 |
| 8 | 9.4016 | -7.9448E-02 | -1.7171E+00 | 8.1449E+00 | -2.239E+01 | 3.6842E+01 | -3.8397E+01 | 1.6931E+01 |
| 9 | -2.6399 | -3.9853E-01 | 3.7001E-03 | 1.4023E+00 | -2.1333E+00 | 6.2356E-01 | 3.7807E+00 | -3.3487E+00 |
| 10 | -13.859 | -9.1265E-01 | 1.5858E+00 | -1.8295E+00 | 1.4891E+00 | -7.8392E-01 | 2.3349E-01 | -3.0062E-02 |
| 11 | -3.988 | -5.3884E-01 | 8.7568E-01 | -1.0188E+00 | 7.5798E-01 | -3.4947E-01 | 8.9776E-02 | -9.7537E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.92 | mm | 0.00768 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.5 | mm | 0.084 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.5 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.46 | mm | 0.0197 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.08 | mm | 0.00864 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.31 | mm | 0.0105 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
