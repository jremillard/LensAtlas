# Miniature camera lens, 5 elements, 1.94 mm, f/2

- lens: US8649113B1/table-21
- source: US8649113B1
- example: Table 21, TABLE-US-00021 in text.md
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
| 1 | 1.205 | 0.22 | 1.64 / 23.3 | element 1, asphere |
| 2 | 0.855 | 0.102 | air | asphere |
| 3 | infinity | -0.052 | air | stop |
| 4 | 0.787 | 0.427 | 1.544 / 55.9 | element 2, asphere |
| 5 | 8.796 | 0.075 | air | asphere |
| 6 | -37.866 | 0.22 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.769 | 0.067 | air | asphere |
| 8 | -14.073 | 0.839 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.524 | 0.03 | air | asphere |
| 10 | 2.002 | 0.293 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.426 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.181 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -6.1999 | 1.4476E-01 | 8.7427E-01 | -2.6715E+00 | 3.2635E+00 | -7.5683E-01 | 0 | 0 |
| 2 | -9.3781 | 1.6393E-01 | -2.5634E-01 | 8.2233E+00 | -4.876E+01 | 9.9756E+01 | 0 | 0 |
| 4 | -6.7772 | 1.0233E-01 | 5.4533E-01 | -3.7887E+00 | 5.0232E+00 | 0 | 0 | 0 |
| 5 | -18.332 | -1.0271E+00 | -9.219E-01 | -3.9733E+00 | 1.1406E+01 | 0 | 0 | 0 |
| 6 | -30 | -1.8566E+00 | 2.2045E+00 | -2.5116E+01 | 9.8778E+01 | -1.1523E+02 | 0 | 0 |
| 7 | 2.9774 | -8.0954E-01 | 8.9712E-01 | -9.2049E-01 | -1.5434E+00 | -2.8535E-08 | 0 | 0 |
| 8 | 3 | 1.6889E-01 | -1.7069E+00 | 7.2697E+00 | -2.2354E+01 | 3.6842E+01 | -3.8397E+01 | 1.6931E+01 |
| 9 | -3.5481 | -4.0832E-01 | 5.7765E-02 | 1.3777E+00 | -2.0993E+00 | 8.0423E-01 | 3.9466E+00 | -3.7735E+00 |
| 10 | -2.4199 | -1.2271E+00 | 1.5957E+00 | -1.7041E+00 | 1.5153E+00 | -8.0464E-01 | 2.1331E-01 | -2.5195E-02 |
| 11 | -4.0803 | -5.8916E-01 | 8.8795E-01 | -1.0309E+00 | 7.5848E-01 | -3.4638E-01 | 8.8983E-02 | -9.8197E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.94 | mm | 0.00776 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.09 | mm | 0.0487 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.56 | mm | 0.0125 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.98 | mm | 0.00784 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.08 | mm | 0.00864 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
