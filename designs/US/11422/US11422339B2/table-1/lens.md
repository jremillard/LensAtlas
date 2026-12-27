# Camera lens, 7 elements, 2.2 mm

- lens: US11422339B2/table-1
- source: US11422339B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements with spherical surfaces only. The focal length is 2.2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.559 | 1.05 | 1.773 / 49.6 | element 1 |
| 2 | 3.463 | 2.235 | air |  |
| 3 | 71.168 | 0.75 | 1.544 / 56 | element 2 |
| 4 | 2.788 | 0.761 | air |  |
| 5 | 8.794 | 3.4 | 1.632 / 23 | element 3 |
| 6 | -8.881 | 0.22 | air |  |
| 7 | -33.05 | 0.95 | 1.632 / 23 | element 4 |
| 8 | 8.441 | 0.14 | air |  |
| 9 | infinity | 0.2 | air | stop |
| 10 | 6.376 | 2.258 | 1.497 / 81.5 | element 5 |
| 11 | -3.837 | 0.1 | air |  |
| 12 | 5.007 | 2.66 | 1.531 / 55.7 | element 6 |
| 13 | -4.459 | 0.1 | air |  |
| 14 | -3.971 | 0.95 | 1.632 / 23 | element 7 |
| 15 | -38.58 | 1 | air |  |
| 16 | infinity | 0.8 | 1.517 / 64.1 |  |
| 17 | infinity | 1.926 | air |  |
| 18 | infinity | -0.032139 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.518 | mm | 0.0521 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.353 | mm | 0.0428 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.554 | mm | 0.0604 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.545 | mm | 0.0844 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.92 | mm | 0.0394 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -7.08 | mm | 0.0566 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
