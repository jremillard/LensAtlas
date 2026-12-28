# Miniature camera lens, 4 elements, 3.38 mm, f/2.9

- lens: US8358473B2/table-7
- source: US8358473B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 2.9
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens for image pickup". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.38 mm at f/2.9, with a half field of
34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.32589 | 0.461 | 1.544 / 55.9 | element 1, asphere |
| 2 | 14.275 | 0.05 | air | asphere |
| 3 | infinity | 0.02 | air | stop |
| 4 | 2.41398 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.26524 | 0.544 | air | asphere |
| 6 | -2.26485 | 0.512 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.92279 | 0.521 | air | asphere |
| 8 | 1.26151 | 0.632 | 1.535 / 56.3 | element 4, asphere |
| 9 | 1.1187 | 0.6 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.0106828 | 2.23769E-02 | 2.27375E-02 | 4.35646E-02 | -1.56208E-02 | 0 | 0 |
| 2 | -34.0769 | -3.48808E-02 | 2.72496E-01 | -5.4938E-01 | 3.64034E-01 | 0 | 0 |
| 4 | -32.6928 | 7.72565E-02 | -2.22905E-01 | 3.81232E-01 | -7.20717E-01 | 0 | 0 |
| 5 | 1.63897 | -2.52437E-01 | 2.24639E-01 | -6.89445E-01 | 7.42416E-01 | -1.27804E+00 | 0 |
| 6 | -2.35841 | -2.63179E-01 | 1.39406E-01 | -3.3401E-01 | 1.82712E-01 | 4.12067E-01 | 0 |
| 7 | -0.0358077 | -4.06146E-01 | 4.78663E-01 | -5.43624E-01 | 2.62151E-01 | 0 | 0 |
| 8 | -5.00438 | -2.37944E-01 | 1.08376E-01 | -2.13673E-02 | 2.89959E-04 | 6.69087E-04 | -8.17958E-05 |
| 9 | -3.97936 | -1.50752E-01 | 6.63485E-02 | -2.53286E-02 | 6.39604E-03 | -1.00129E-03 | 7.79899E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.44 | mm | 0.0355 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.32 | mm | 0.123 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 34.13 | mm | 0.273 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
