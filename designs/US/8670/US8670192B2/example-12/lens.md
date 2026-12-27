# Camera lens, 5 elements, 4.48 mm

- lens: US8670192B2/example-12
- source: US8670192B2
- example: Example 12, TABLE-US-00012 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.48
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 4.48 mm.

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
| 1 | -20.6485 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 3.3471 | 1.5362 | air |  |
| 3 | 6.3853 | 3.4856 | 1.804 / 46.6 | element 2 |
| 4 | -6.7446 | 0.3108 | air |  |
| 5 | infinity | 1.9482 | air | stop |
| 6 | -3.0432 | 0.7 | 1.61396 / 25.5 | element 3 |
| 7 | 6.6761 | 0.15 | air |  |
| 8 | 4.4417 | 1.6444 | 1.53389 / 56 | element 4 |
| 9 | -5.2058 | 0.2 | air |  |
| 10 | 5.7589 | 1.6 | 1.53389 / 56 | element 5 |
| 11 | -14.5488 | 4 | air |  |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.4004 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.48 | mm | 0.0179 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
