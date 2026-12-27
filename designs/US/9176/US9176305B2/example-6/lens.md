# Camera lens, 6 elements, 4.62 mm

- lens: US9176305B2/example-6
- source: US9176305B2
- example: Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.62
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.62 mm.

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
| 1 | 15.4575 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.26 | 1.75 | air |  |
| 3 | 13.6719 | 2.8 | 1.883 / 40.8 | element 2 |
| 4 | -6.8257 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -8.2278 | 0.8 | 1.61396 / 25.5 | element 3 |
| 7 | 5.8228 | 0.5 | air |  |
| 8 | infinity | 2.95 | 1.6228 / 57.1 | element 4 |
| 9 | -4.9433 | 0.15 | air |  |
| 10 | 5.4172 | 2.85 | 1.53389 / 56 | element 5 |
| 11 | -5.4513 | 1 | air |  |
| 12 | -5.8223 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 2.1042 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.62 | mm | 0.0185 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.41 | mm | 0.0593 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.51 | mm | 0.0441 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.44 | mm | 0.0435 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.94 | mm | 0.0635 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.66 | mm | 0.0613 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
