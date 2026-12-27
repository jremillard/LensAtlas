# Camera lens, 5 elements, 5.1 mm

- lens: US8670192B2/example-14
- source: US8670192B2
- example: Example 14, TABLE-US-00014 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 5.1 mm.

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
| 1 | -5.7499 | 1.196 | 1.62041 / 60.3 | element 1 |
| 2 | 3.5117 | 1.1482 | air |  |
| 3 | 5.8779 | 3.4859 | 1.788 / 47.4 | element 2 |
| 4 | -6.926 | 0.5203 | air |  |
| 5 | infinity | 1.7679 | air | stop |
| 6 | -8.3685 | 0.7 | 1.61396 / 25.5 | element 3 |
| 7 | 4.3815 | 0.15 | air |  |
| 8 | 5.1185 | 1.8 | 1.53389 / 56 | element 4 |
| 9 | -7.4307 | 0.2 | air |  |
| 10 | 5.6183 | 1.4002 | 1.53389 / 56 | element 5 |
| 11 | -89.1466 | 4 | air |  |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 2.892 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.1 | mm | 0.051 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
