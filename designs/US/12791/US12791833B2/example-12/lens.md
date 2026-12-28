# Camera lens, 11 elements, 8.23 mm, f/5.6

- lens: US12791833B2/example-12
- source: US12791833B2
- example: Example 12, TABLE-US-00026 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.23
- f_number: 5.6
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 8.23 mm at f/5.6, with a half field of
35.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.4399 | 1.5357 | 1.90366 / 31.34 | element 1 |
| 2 | 5.3606 | 1.5166 | air |  |
| 3 | 25.0814 | 0.9998 | 1.83481 / 42.74 | element 2 |
| 4 | 7.8088 | 0.9351 | air |  |
| 5 | -128.6083 | 1.0098 | 1.59522 / 67.73 | element 3 |
| 6 | 6.0426 | 3.6101 | 1.83481 / 42.74 | element 4 |
| 7 | -13.778 | 0.0998 | air |  |
| 8 | 12.101 | 1 | 1.497 / 81.54 | element 5 |
| 9 | 3.8146 | 0.77 | air |  |
| 10 | 5.4961 | 2.8446 | 1.8044 / 39.58 | element 6 |
| 11 | 8.1488 | 0.8771 | air |  |
| 12 | infinity | 0.5001 | air | stop |
| 13 | -79.9994 | 2.4253 | 1.72916 / 54.68 | element 7 |
| 14 | -6.6111 | 0.711 | air |  |
| 15 | 50.6792 | 0.9998 | 1.80809 / 22.76 | element 8 |
| 16 | 8.9499 | 0.5001 | air |  |
| 17 | 12.8929 | 4.3404 | 1.497 / 81.54 | element 9 |
| 18 | -7.0602 | 0.7499 | 1.89286 / 20.36 | element 10 |
| 19 | -11.5877 | 3.202 | air |  |
| 20 | infinity | 2.4122 | 1.89286 / 20.36 | element 11 |
| 21 | -22.5663 | 4 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 2 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.3552 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.23 | mm | 0.0329 | printed | TABLE-US-00026 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.34 | mm | 0.0294 | printed | TABLE-US-00026 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
