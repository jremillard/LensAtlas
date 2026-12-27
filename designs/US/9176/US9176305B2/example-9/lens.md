# Camera lens, 6 elements, 5.73 mm

- lens: US9176305B2/example-9
- source: US9176305B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.73
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 5.73 mm.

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
| 1 | 15.4937 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.6799 | 1.75 | air |  |
| 3 | 5.1194 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -16.9897 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -4.39 | 0.8 | 1.61396 / 25.5 | element 3 |
| 7 | 5.2986 | 0.5 | air |  |
| 8 | 40.0009 | 2.95 | 1.5168 / 64.2 | element 4 |
| 9 | -5.1357 | 0.15 | air |  |
| 10 | 3.9859 | 2.85 | 1.51104 / 56.8 | element 5 |
| 11 | -8.1683 | 1 | air |  |
| 12 | -8.5372 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.1295 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.73 | mm | 0.0229 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.67 | mm | 0.0694 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.79 | mm | 0.0303 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.01 | mm | 0.0721 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.69 | mm | 0.0455 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -12.39 | mm | 0.0991 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
