# Camera lens, 5 elements, 5.66 mm

- lens: US8670192B2/example-3
- source: US8670192B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.66
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 5.66 mm.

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
| 1 | -24.8732 | 1.4375 | 1.58913 / 61.1 | element 1 |
| 2 | 4.1704 | 2.5882 | air |  |
| 3 | 9.6571 | 4.1894 | 1.7725 / 49.6 | element 2 |
| 4 | -8.0848 | 0.8425 | air |  |
| 5 | infinity | 2.4039 | air | stop |
| 6 | -3.6498 | 0.8414 | 1.61396 / 25.5 | element 3 |
| 7 | 8.0394 | 0.1803 | air |  |
| 8 | 5.0595 | 2.0273 | 1.53389 / 56 | element 4 |
| 9 | -6.8684 | 0.2404 | air |  |
| 10 | 8.043 | 1.9232 | 1.53389 / 56 | element 5 |
| 11 | -17.3958 | 4.8079 | air |  |
| 12 | infinity | 0.601 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.939 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.66 | mm | 0.0226 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
