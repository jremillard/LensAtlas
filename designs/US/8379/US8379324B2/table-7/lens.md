# Miniature camera lens, 5 elements, 4.17 mm, f/2.44

- lens: US8379324B2/table-7
- source: US8379324B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: 2.44
- half_field_deg: 34.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 4.17 mm at f/2.44, with a half field of
34.6 degrees.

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
- Half field: 34.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.74982 | 0.624 | 1.544 / 55.9 | element 1, asphere |
| 2 | -14.7791 | 0.009 | air | asphere |
| 3 | infinity | 0.115 | air | stop |
| 4 | -4.3908 | 0.264 | 1.634 / 23.8 | element 2, asphere |
| 5 | -18.7617 | 0.498 | air | asphere |
| 6 | -2.31749 | 0.377 | 1.634 / 23.8 | element 3, asphere |
| 7 | -15.3933 | 0.306 | air | asphere |
| 8 | 6.249 | 1.044 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.11469 | 0.52 | air | asphere |
| 10 | -0.99384 | 0.345 | 1.544 / 55.9 | element 5, asphere |
| 11 | -18.4502 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.333 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.913257 | 1.27045E-02 | 2.74654E-02 | -5.04598E-02 | 4.25743E-02 | -3.36572E-02 | 5.15176E-03 | 0 |
| 2 | -1 | -2.06057E-02 | 4.93646E-02 | -7.1099E-02 | -4.72814E-02 | 1.18791E-01 | -5.35846E-02 | 0 |
| 4 | -10 | -2.61372E-02 | 1.6126E-01 | -3.05703E-01 | 2.36214E-01 | -1.07113E-01 | 8.38942E-02 | 0 |
| 5 | -1 | -5.10255E-02 | 6.96161E-02 | -1.51333E-01 | 3.38989E-02 | 3.27215E-02 | 4.06116E-03 | 0 |
| 6 | 3 | -3.17271E-01 | 7.92072E-02 | -1.06057E-01 | 1.6311E-01 | -2.50721E-02 | 5.01624E-04 | 0 |
| 7 | -1 | -3.00743E-01 | 2.10175E-01 | -1.19082E-01 | 7.13337E-02 | -6.43791E-03 | -3.75455E-03 | 0 |
| 8 | -1 | -1.40069E-01 | 7.09015E-02 | 9.38216E-03 | -1.91191E-02 | 6.46984E-03 | -7.85642E-04 | 0 |
| 9 | -0.764055 | 9.05594E-02 | -3.18076E-02 | 3.56283E-02 | -1.10176E-02 | 1.19316E-03 | -2.86394E-05 | 0 |
| 10 | -2.00233 | 1.13331E-01 | -4.23894E-02 | 7.60914E-03 | -6.7267E-04 | 5.38167E-05 | -4.10511E-06 | -3.29942E-08 |
| 11 | -1 | 3.46905E-02 | -1.64984E-02 | 2.07772E-03 | 1.74151E-05 | -2.14689E-05 | -1.76468E-06 | 4.02907E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.11 | mm | 0.0729 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.35 | mm | 0.0348 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.83 | mm | 0.0146 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.94 | mm | 0.0155 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
