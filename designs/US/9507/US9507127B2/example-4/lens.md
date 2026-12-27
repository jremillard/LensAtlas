# Camera lens, 7 elements, 4.91 mm

- lens: US9507127B2/example-4
- source: US9507127B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.91
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 4.91 mm.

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
| 1 | 19.5671 | 0.7999 | 1.7725 / 49.6 | element 1 |
| 2 | 3.9995 | 2.2 | air |  |
| 3 | -64.5178 | 2.7 | 1.9229 / 20.9 | element 2 |
| 4 | -9.6381 | 0.2497 | air |  |
| 5 | 30.8617 | 3.55 | 1.618 / 63.3 | element 3 |
| 6 | -7.0917 | 0.2 | air |  |
| 7 | infinity | 0.7496 | air | stop |
| 8 | -10.5844 | 0.8 | 1.9229 / 18.9 | element 4 |
| 9 | 10.8471 | 0.6 | air |  |
| 10 | -82.7195 | 3 | 1.8061 / 40.9 | element 5 |
| 11 | -7.0089 | 0.1072 | air |  |
| 12 | 7.6129 | 3.6 | 1.618 / 63.3 | element 6 |
| 13 | -7.6128 | 0.8502 | air |  |
| 14 | -5.4925 | 0.8999 | 1.6034 / 38 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.80562 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.91 | mm | 0.0196 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
