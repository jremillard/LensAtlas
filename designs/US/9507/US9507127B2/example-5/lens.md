# Camera lens, 7 elements, 4.89 mm

- lens: US9507127B2/example-5
- source: US9507127B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.89
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 4.89 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.8808 | 0.7999 | 1.7725 / 49.6 | element 1 |
| 2 | 3.9724 | 2.1179 | air |  |
| 3 | -133.6526 | 2.7 | 1.9229 / 20.9 | element 2 |
| 4 | -10.1653 | 0.2497 | air |  |
| 5 | 33.3742 | 3.55 | 1.618 / 63.3 | element 3 |
| 6 | -6.8191 | 0.2 | air |  |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -9.0334 | 0.9781 | 1.9229 / 18.9 | element 4 |
| 9 | 12.9643 | 0.6 | air |  |
| 10 | -132.8394 | 3 | 1.8061 / 40.9 | element 5 |
| 11 | -6.8855 | 0.1072 | air |  |
| 12 | 7.7158 | 3.6 | 1.618 / 63.3 | element 6 |
| 13 | -7.7157 | 0.8801 | air |  |
| 14 | -5.5336 | 0.8999 | 1.6364 / 34.5 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.64988 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.89 | mm | 0.0196 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
