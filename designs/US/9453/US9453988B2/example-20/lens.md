# Camera lens, 6 elements, 4.52 mm

- lens: US9453988B2/example-20
- source: US9453988B2
- example: Example 20, TABLE-US-00020 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.52
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.52 mm.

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
| 1 | 21.6446 | 0.9 | 1.713 / 53.9 | element 1 |
| 2 | 3.6544 | 3.49698 | air |  |
| 3 | 11.777 | 3.2 | 1.883 / 40.8 | element 2 |
| 4 | -7.8662 | -0.1 | air |  |
| 5 | infinity | 1.3183 | air | stop |
| 6 | -100.0113 | 0.7 | 1.6336 / 23.6 | element 3 |
| 7 | 3.826 | 0.5 | air |  |
| 8 | 12.8023 | 2.1 | 1.53114 / 55.4 | element 4 |
| 9 | -4.2043 | 0.18 | air |  |
| 10 | 6.9458 | 2.3 | 1.53114 / 55.4 | element 5 |
| 11 | -15.8253 | 0.8 | air |  |
| 12 | -7.1423 | 0.7 | 1.6336 / 23.6 | element 6 |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.68157 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52 | mm | 0.0181 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
