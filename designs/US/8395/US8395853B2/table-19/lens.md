# Miniature camera lens, 5 elements, 3 mm, f/2.9

- lens: US8395853B2/table-19
- source: US8395853B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.9
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image pick-up optical system". It
has 5 elements and 10 aspheric surfaces. The focal length is 3 mm at f/2.9, with a half field of
37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.128605 | 0.7 | 1.535 / 56.3 | element 1, asphere |
| 2 | 0.849184 | 1.06 | air | asphere |
| 3 | infinity | 0.127 | air | stop |
| 4 | 30.016594 | 0.542 | 1.633 / 23.4 | element 2, asphere |
| 5 | -4.594588 | 0.07 | air | asphere |
| 6 | 2.989648 | 0.983 | 1.678 / 55.2 | element 3, asphere |
| 7 | -1.84528 | 0.093 | air | asphere |
| 8 | -1.538634 | 0.364 | 1.633 / 23.4 | element 4, asphere |
| 9 | 8.485811 | 0.716 | air | asphere |
| 10 | 2.200097 | 0.864 | 1.53 / 55.8 | element 5, asphere |
| 11 | 24.006622 | 1.2 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 0.4 | air |  |
| 14 | infinity | 0.4 | 1.516 / 64.1 |  |
| 15 | infinity | 0.506 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.597103 | -6.22953E-03 | -3.12355E-03 | -1.89971E-03 | 2.20647E-04 | 0 |
| 2 | -1.14363 | 1.78331E-01 | -4.40017E-02 | 2.91929E-01 | -3.51358E-01 | 1.30021E-01 |
| 4 | 0 | 3.75334E-02 | -1.62392E-03 | 1.37997E-02 | -2.54475E-02 | 0 |
| 5 | -10.1563 | -8.01553E-03 | 1.45776E-04 | 1.16539E-02 | -4.69357E-03 | 0 |
| 6 | -0.107704 | 1.97041E-03 | 3.34474E-03 | -2.53235E-03 | 0 | 0 |
| 7 | -0.308481 | -3.56945E-03 | 4.94327E-03 | -2.81634E-03 | 5.04634E-04 | 0 |
| 8 | -1.25454 | 3.1112E-03 | -3.69923E-03 | -6.02411E-05 | -1.01199E-03 | 0 |
| 9 | 8.69986 | 1.21044E-03 | 1.88298E-02 | 1.06671E-05 | -7.90867E-04 | 0 |
| 10 | -4.21906 | 3.24297E-02 | -2.63725E-03 | 4.89137E-04 | -7.93394E-06 | 0 |
| 11 | -1 | 5.77113E-02 | 1.80119E-03 | -1.97523E-03 | 3.28925E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.27 | mm | 0.0262 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.34 | mm | 0.0507 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.83 | mm | 0.0146 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.03 | mm | 0.0162 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.51 | mm | 0.0361 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
