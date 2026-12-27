# Camera lens, 5 elements, 5.39 mm

- lens: US8670192B2/example-13
- source: US8670192B2
- example: Example 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.39
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 5.39 mm.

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
| 1 | -49.0584 | 1.4375 | 1.58913 / 61.1 | element 1 |
| 2 | 4.1188 | 2.4024 | air |  |
| 3 | 9.2203 | 4.1894 | 1.7725 / 49.6 | element 2 |
| 4 | -8.1764 | 1.6871 | air |  |
| 5 | infinity | 2.4039 | air | stop |
| 6 | -4.2965 | 0.8414 | 1.61396 / 25.5 | element 3 |
| 7 | 9.2384 | 0.1803 | air |  |
| 8 | 5.1396 | 2.2586 | 1.53389 / 56 | element 4 |
| 9 | -6.8954 | 0.2404 | air |  |
| 10 | 7.5892 | 1.9232 | 1.53389 / 56 | element 5 |
| 11 | -17.2385 | 3 | air |  |
| 12 | infinity | 0.601 | 1.5168 / 64.2 |  |
| 13 | infinity | 1.5865 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.39 | mm | 0.0216 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
