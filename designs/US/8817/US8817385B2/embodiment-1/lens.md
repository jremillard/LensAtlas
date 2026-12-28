# Miniature camera lens, 5 elements, 3.16 mm, f/2.2

- lens: US8817385B2/embodiment-1
- source: US8817385B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.16
- f_number: 2.2
- half_field_deg: 34.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.16 mm at f/2.2, with a
half field of 34.7 degrees.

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
- Half field: 34.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.212 | air | stop |
| 2 | 1.27 | 0.497 | 1.544 / 55.9 | element 1, asphere |
| 3 | 6.301 | 0.169 | air | asphere |
| 4 | 6.829 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.937 | 0.117 | air | asphere |
| 6 | 12.908 | 0.425 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.34 | 0.245 | air | asphere |
| 8 | -0.801 | 0.297 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.934 | 0.105 | air | asphere |
| 10 | -9.363 | 1 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.85 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.245 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.51201 | -6.2634E-02 | 3.3366E-01 | -1.2087E+00 | 1.7837E+00 | -2.6578E-01 | -1.4697E+00 | 0 |
| 3 | 2.0605 | -1.1443E-01 | -3.2925E-03 | 3.3384E-01 | -9.3256E-01 | -6.4624E-01 | 4.1673E-01 | 0 |
| 4 | -5.0251 | -5.9601E-01 | 6.5348E-01 | -7.1405E-01 | -6.421E-01 | -4.5829E-01 | 1.0984E+00 | 0 |
| 5 | -14.652 | -2.9037E-01 | 5.1397E-01 | -4.7797E-01 | -1.0257E-02 | -1.201E-02 | -3.5308E-03 | 0 |
| 6 | -25.859 | -1.4274E-01 | 4.8759E-02 | 6.8035E-01 | -2.0206E-01 | -1.694E+00 | 2.886E+00 | -1.9127E+00 |
| 7 | 0.30123 | 6.7097E-02 | 5.4985E-02 | 1.0554E-01 | 5.2889E-01 | -4.5973E-01 | 7.5081E-02 | 4.2426E-03 |
| 8 | -1.9594 | 2.2655E-01 | -3.6343E-01 | 9.6867E-01 | -1.0445E+00 | 1.8527E-01 | 3.3075E-01 | -4.243E-01 |
| 9 | -0.76832 | 2.3688E-01 | -1.3167E-01 | 2.1786E-01 | 7.9913E-02 | -1.7207E-01 | -1.3861E-01 | 1.2263E-01 |
| 10 | -13.402 | -3.533E-01 | 1.0374E-01 | 3.4265E-02 | -2.2294E-02 | -2.6897E-02 | -1.6869E-02 | 2.4102E-02 |
| 11 | -10.131 | -1.113E-01 | 5.4746E-02 | -2.4847E-02 | 6.5472E-03 | -9.3365E-04 | 8.0784E-06 | 1.1641E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.16 | mm | 0.0126 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.83 | mm | 0.0226 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.31 | mm | 0.0345 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -68.36 | mm | 0.547 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.75 | mm | 0.022 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
