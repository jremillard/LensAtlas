# Camera lens, 6 elements, 4.44 mm

- lens: US9453988B2/example-16
- source: US9453988B2
- example: Example 16, TABLE-US-00016 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.44 mm.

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
| 1 | 19.9928 | 0.9 | 1.755 / 52.3 | element 1 |
| 2 | 3.3988 | 2.96789 | air |  |
| 3 | 10.3382 | 3.55001 | 1.83481 / 42.7 | element 2 |
| 4 | -6.973 | -0.1 | air |  |
| 5 | infinity | 1.34748 | air | stop |
| 6 | -99.9998 | 0.695 | 1.6336 / 23.6 | element 3 |
| 7 | 3.6176 | 0.5 | air |  |
| 8 | 13.4972 | 2.1 | 1.53114 / 55.4 | element 4 |
| 9 | -4.2196 | 0.18 | air |  |
| 10 | 6.5268 | 2.25176 | 1.53114 / 55.4 | element 5 |
| 11 | -14.9943 | 0.80671 | air |  |
| 12 | -7.8118 | 0.7 | 1.6336 / 23.6 | element 6 |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.85953 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44 | mm | 0.0178 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
