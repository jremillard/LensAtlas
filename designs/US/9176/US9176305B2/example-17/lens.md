# Camera lens, 6 elements, 4.21 mm

- lens: US9176305B2/example-17
- source: US9176305B2
- example: Example 17, TABLE-US-00017 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.21 mm.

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
| 1 | 11.1081 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.2171 | 1.5 | air |  |
| 3 | 16.2238 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -28.5694 | 0.95 | air |  |
| 5 | -20.9426 | 0.8 | 1.61396 / 25.5 | element 3 |
| 6 | 5.4512 | 0.25 | air |  |
| 7 | infinity | 0.25 | air | stop |
| 8 | 28.8034 | 2.9 | 1.58313 / 59.4 | element 4 |
| 9 | -3.8918 | 0.15 | air |  |
| 10 | 4.5559 | 3 | 1.53389 / 56 | element 5 |
| 11 | -6.6767 | 1 | air |  |
| 12 | -4.9723 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.0784 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00017 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.38 | mm | 0.067 | printed | TABLE-US-00017 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.03 | mm | 0.0962 | printed | TABLE-US-00017 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.96 | mm | 0.0557 | printed | TABLE-US-00017 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.08 | mm | 0.0486 | printed | TABLE-US-00017 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.59 | mm | 0.0447 | printed | TABLE-US-00017 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.35 | mm | 0.0508 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
