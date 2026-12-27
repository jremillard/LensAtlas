# Camera lens, 6 elements, 4.39 mm

- lens: US9176305B2/example-7
- source: US9176305B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 4.39 mm.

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
| 1 | 15.4696 | 1.75 | 1.755 / 52.3 | element 1 |
| 2 | 3.4794 | 1.75 | air |  |
| 3 | 8.6639 | 2.5 | 1.883 / 40.8 | element 2 |
| 4 | -16.9646 | 0.25 | air |  |
| 5 | infinity | 0.7 | air | stop |
| 6 | -13.0471 | 0.8 | 1.63355 / 23.6 | element 3 |
| 7 | 6.0265 | 0.5 | air |  |
| 8 | 40.0006 | 2.95 | 1.58313 / 59.4 | element 4 |
| 9 | -4.089 | 0.15 | air |  |
| 10 | 4.7573 | 2.85 | 1.53389 / 56 | element 5 |
| 11 | -6.758 | 1 | air |  |
| 12 | -4.8327 | 0.7 | 1.92286 / 18.9 | element 6 |
| 13 | -35 | 1.5 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.1235 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.0176 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.34 | mm | 0.0507 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.81 | mm | 0.0545 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.4 | mm | 0.0512 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.52 | mm | 0.0522 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.72 | mm | 0.0458 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.14 | mm | 0.0491 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
