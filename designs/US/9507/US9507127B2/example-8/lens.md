# Camera lens, 7 elements, 5 mm

- lens: US9507127B2/example-8
- source: US9507127B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 5 mm.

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
| 1 | 21.6205 | 0.8 | 1.7725 / 49.6 | element 1 |
| 2 | 3.48 | 1.8847 | air |  |
| 3 | 43.5111 | 2.5 | 1.9229 / 20.9 | element 2 |
| 4 | -14.9446 | 0.2999 | air |  |
| 5 | 13.5452 | 3.4985 | 1.618 / 63.3 | element 3 |
| 6 | -5.3399 | 0.2 | air |  |
| 7 | infinity | 0.6999 | air | stop |
| 8 | -34.4208 | 0.8001 | 1.9229 / 18.9 | element 4 |
| 9 | 6.5967 | 0.8 | air |  |
| 10 | 107.1736 | 2.4033 | 1.8061 / 40.9 | element 5 |
| 11 | -9.1985 | 0.1072 | air |  |
| 12 | 6.1084 | 3.0002 | 1.618 / 63.3 | element 6 |
| 13 | -21.7654 | 0.8502 | air |  |
| 14 | -7.072 | 0.8502 | 1.6009 / 41.4 | element 7 |
| 15 | infinity | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 1.86174 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
