# Camera lens, 6 elements, 4.14 mm

- lens: US9176305B2/example-8
- source: US9176305B2
- example: Example 8, TABLE-US-00008 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.14
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.14 mm.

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
| 1 | 15.4886 | 1.75 | 1.58913 / 61.1 | element 1 |
| 2 | 3.3535 | 1.75 | air |  |
| 3 | 15.9048 | 2.5 | 1.7725 / 49.6 | element 2 |
| 4 | -16.7861 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -13.1461 | 0.8 | 1.58362 / 30.2 | element 3 |
| 7 | 6.33 | 0.5 | air |  |
| 8 | 19.9125 | 2.95 | 1.58913 / 61.1 | element 4 |
| 9 | -3.9576 | 0.15 | air |  |
| 10 | 4.9183 | 2.85 | 1.5338 / 56 | element 5 |
| 11 | -6.4421 | 1 | air |  |
| 12 | -4.4626 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.1295 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.14 | mm | 0.0166 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.68 | mm | 0.0614 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 10.94 | mm | 0.0875 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.21 | mm | 0.0577 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.87 | mm | 0.047 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.72 | mm | 0.0458 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.6 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
