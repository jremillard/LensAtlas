# Camera lens, 5 elements, 4.13 mm

- lens: US8670192B2/example-17
- source: US8670192B2
- example: Example 17, TABLE-US-00017 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.13
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 4.13 mm.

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
| 1 | -20.0019 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 3.1076 | 1.2157 | air |  |
| 3 | 5.0305 | 3.4851 | 1.804 / 46.6 | element 2 |
| 4 | -7.1446 | 0.1243 | air |  |
| 5 | infinity | 1.9342 | air | stop |
| 6 | -4.4273 | 0.7 | 1.6515 / 20.5 | element 3 |
| 7 | 13.5091 | 0.15 | air |  |
| 8 | 6.2196 | 1.1555 | 1.53389 / 56 | element 4 |
| 9 | -12.1878 | 0.2 | air |  |
| 10 | 3.9633 | 1.6 | 1.53389 / 56 | element 5 |
| 11 | -12.1764 | 3 | air |  |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.1001 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.13 | mm | 0.0165 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
