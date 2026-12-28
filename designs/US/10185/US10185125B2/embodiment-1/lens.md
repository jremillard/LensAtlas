# Miniature camera lens, 5 elements, 2.89 mm, f/2.3

- lens: US10185125B2/embodiment-1
- source: US10185125B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 2.3
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 2.89 mm at f/2.3, with a half field of 42 degrees.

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
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.149 | 0.395 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.796 | 0.063 | air | asphere |
| 3 | infinity | 0.147 | air | stop |
| 4 | 100 | 0.352 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.3 | 0.086 | air | asphere |
| 6 | -2.573 | 0.23 | 1.671 / 19.5 | element 3, asphere |
| 7 | 59.992 | 0.261 | air | asphere |
| 8 | -5.828 | 0.894 | 1.614 / 26 | element 4, asphere |
| 9 | -0.678 | 0.03 | air | asphere |
| 10 | 13.263 | 0.311 | 1.614 / 26 | element 5, asphere |
| 11 | 0.597 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.59764 | -7.8237E-02 | 2.7393E-01 | -1.7651E+00 | 4.0926E+00 | -4.7871E+00 | 7.4303E-01 | 0 |
| 2 | -2.8496 | -1.6112E-02 | -2.1375E-01 | 4.1203E-01 | -2.3094E+00 | 1.8909E+00 | 0 | 0 |
| 4 | 16.261 | -2.3763E-01 | 4.9292E-01 | -7.464E+00 | 3.6093E+01 | -8.8696E+01 | 8.4238E+01 | 0 |
| 5 | 1.3038 | -6.9002E-01 | 1.5076E+00 | -1.5598E+00 | -1.8592E+00 | 2.4695E+00 | 0 | 0 |
| 6 | 12.09 | -1.0531E+00 | 3.4547E+00 | -4.1067E+00 | -2.1311E+00 | 7.0217E+00 | -3.7791E+00 | 0 |
| 7 | -36.637 | -7.3084E-01 | 2.0152E+00 | -3.5976E+00 | 4.2254E+00 | -4.2013E+00 | 2.3075E+00 | 0 |
| 8 | -59.003 | -3.0066E-01 | 4.0055E-02 | -1.3519E+00 | 3.2777E+00 | -2.2355E+00 | -1.5163E+00 | 1.8559E+00 |
| 9 | -5.5102 | -2.5263E-01 | -3.551E-01 | 1.2277E+00 | -1.9959E+00 | 1.8499E+00 | -8.4376E-01 | 1.466E-01 |
| 10 | 38.591 | -4.6549E-01 | -2.1437E-01 | 9.1709E-01 | -8.0362E-01 | 3.3953E-01 | -7.2035E-02 | 6.0997E-03 |
| 11 | -5.8795 | -2.9468E-01 | 2.4713E-01 | -1.4143E-01 | 5.3563E-02 | -1.2868E-02 | 1.7549E-03 | -1.0328E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.31 | mm | 0.0265 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.14 | mm | 0.0331 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.67 | mm | 0.0294 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.17 | mm | 0.00936 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.03 | mm | 0.00824 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
