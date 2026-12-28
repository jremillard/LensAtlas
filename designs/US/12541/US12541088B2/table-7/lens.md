# Camera lens, 7 elements, 1 mm, f/5.7

- lens: US12541088B2/table-7
- source: US12541088B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.7
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Objective optical system for endoscope and
endoscope". It has 7 elements with spherical surfaces only. The focal length is 1 mm at f/5.7, with
a half field of 39.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2018 | 1.768 / 71.7 |  |
| 2 | infinity | 0.1614 | air |  |
| 3 | 4.2121 | 0.2341 | 1.90043 / 37.37 | element 1 |
| 4 | 0.908 | 0.2187 | air |  |
| 5 | infinity | 0.385 | 2.0509 / 26.94 |  |
| 6 | infinity | 0.0134 | air |  |
| 7 | infinity | 0.4852 | 2.0509 / 26.94 |  |
| 8 | infinity | 0.6628 | 2.0509 / 26.94 |  |
| 9 | infinity | 0.4842 | 2.0509 / 26.94 |  |
| 10 | infinity | 0.0282 | air | stop |
| 11 | infinity | 0.5165 | 2.1042 / 17.02 | element 2 |
| 12 | -3.2759 | 0.544 | air |  |
| 13 | -4.388 | 0.686 | 1.62299 / 58.16 | element 3 |
| 14 | -0.7691 | 0.234 | 1.89286 / 20.36 | element 4 |
| 15 | -1.3405 | 0.0807 | air |  |
| 16 | 9.705 | 0.6215 | 1.48749 / 70.24 | element 5 |
| 17 | -4.497 | 0.0807 | air |  |
| 18 | -817.1592 | 0.2904 | 1.62004 / 36.26 | element 6 |
| 19 | 2.5754 | 0.6051 | 1.755 / 52.32 | element 7 |
| 20 | -13.4127 | 0.8639 | air |  |
| 21 | infinity | 1.5334 | 2.001 / 29.13 |  |
| 22 | infinity | -0.026756 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.6 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
