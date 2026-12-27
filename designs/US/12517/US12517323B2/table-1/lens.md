# Camera lens, 6 elements, 4.007 mm

- lens: US12517323B2/table-1
- source: US12517323B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.007
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 6 elements with spherical surfaces only. The focal length is 4.007 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.0174 | 0.675 | 1.544 / 56.1 | element 1 |
| 2 | 13.2776 | 0.085 | air |  |
| 3 | 2.8176 | 0.23 | 1.661 / 20.38 | element 2 |
| 4 | 1.9728 | 0.4191 | air |  |
| 5 | 11.4887 | 0.675 | 1.544 / 56.1 | element 3 |
| 6 | -5.4893 | 0.3015 | air |  |
| 7 | -1.1885 | 0.34 | 1.615 / 25.96 | element 4 |
| 8 | -1.6206 | 0.03 | air |  |
| 9 | 2.9156 | 0.5536 | 1.544 / 56.1 | element 5 |
| 10 | 3.4481 | 0.2336 | air |  |
| 11 | 1.278 | 0.4817 | 1.534 / 56.19 | element 6 |
| 12 | 1.0558 | 0.2881 | air |  |
| 13 | infinity | 0.21 | 1.523 / 65.4 |  |
| 14 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.007 | mm | 0.016 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.282 | mm | 0.0343 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.169 | mm | 0.0894 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.924 | mm | 0.0554 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.348 | mm | 0.0828 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 25.394 | mm | 0.203 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -46.282 | mm | 0.37 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
