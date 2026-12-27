# Camera lens, 7 elements, 4.82 mm

- lens: US9507127B2/example-3
- source: US9507127B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.82
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 7
elements with spherical surfaces only. The focal length is 4.82 mm.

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
| 1 | 21.4885 | 0.9 | 1.7725 / 49.6 | element 1 |
| 2 | 4.215 | 2.2 | air |  |
| 3 | 57.7016 | 3.0624 | 1.6889 / 31.1 | element 2 |
| 4 | -10.9634 | 0.3001 | air |  |
| 5 | 36.949 | 3.4767 | 1.618 / 63.3 | element 3 |
| 6 | -7.1861 | 0.2 | air |  |
| 7 | infinity | 0.7499 | air | stop |
| 8 | -10.0009 | 1 | 1.8052 / 25.4 | element 4 |
| 9 | 12.9243 | 0.6 | air |  |
| 10 | -422.9977 | 3.0001 | 1.6935 / 53.2 | element 5 |
| 11 | -5.9633 | 0.1072 | air |  |
| 12 | 7.0131 | 3.5 | 1.618 / 63.3 | element 6 |
| 13 | -7.4273 | 0.88 | air |  |
| 14 | -5.7143 | 0.9001 | 1.7847 / 26.3 | element 7 |
| 15 | 20 | 0.7 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 2.098 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.82 | mm | 0.0193 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
