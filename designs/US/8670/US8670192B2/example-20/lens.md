# Camera lens, 5 elements, 4.36 mm

- lens: US8670192B2/example-20
- source: US8670192B2
- example: Example 20, TABLE-US-00020 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.36
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 4.36 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.9662 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 3.0601 | 1.6148 | air |  |
| 3 | 5.7786 | 3.485 | 1.804 / 46.6 | element 2 |
| 4 | -6.4546 | 0.5379 | air |  |
| 5 | infinity | 1.0481 | air | stop |
| 6 | -4.3738 | 0.7 | 1.71982 / 19.2 | element 3 |
| 7 | 13.5001 | 0.15 | air |  |
| 8 | 12.5714 | 1.4152 | 1.6055 / 51.8 | element 4 |
| 9 | -7.6262 | 0.2 | air |  |
| 10 | 5.6544 | 1.6 | 1.6055 / 51.8 | element 5 |
| 11 | -17.0116 | 4 | air |  |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.9497 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.36 | mm | 0.0174 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
