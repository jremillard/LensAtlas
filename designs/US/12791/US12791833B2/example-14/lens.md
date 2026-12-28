# Camera lens, 11 elements, 8.23 mm, f/5.61

- lens: US12791833B2/example-14
- source: US12791833B2
- example: Example 14, TABLE-US-00030 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.23
- f_number: 5.61
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 8.23 mm at f/5.61, with a half field
of 35.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.6742 | 1.4669 | 1.90366 / 31.34 | element 1 |
| 2 | 5.465 | 1.5178 | air |  |
| 3 | 26.3763 | 0.9998 | 1.83481 / 42.74 | element 2 |
| 4 | 7.9086 | 1.5039 | air |  |
| 5 | infinity | 1.0098 | 1.59522 / 67.73 | element 3 |
| 6 | 6.4572 | 3.3806 | 1.83481 / 42.74 | element 4 |
| 7 | -13.3974 | 0.0999 | air |  |
| 8 | 12.1424 | 1 | 1.497 / 81.54 | element 5 |
| 9 | 3.7528 | 0.5855 | air |  |
| 10 | 5.3881 | 2.4982 | 1.8044 / 39.58 | element 6 |
| 11 | 8.3634 | 1.1612 | air |  |
| 12 | infinity | 0.5001 | air | stop |
| 13 | -79.9993 | 2.4335 | 1.72916 / 54.68 | element 7 |
| 14 | -6.564 | 0.5263 | air |  |
| 15 | 64.7984 | 0.9998 | 1.80809 / 22.76 | element 8 |
| 16 | 8.4934 | 0.5936 | air |  |
| 17 | 13.1015 | 4.3313 | 1.497 / 81.54 | element 9 |
| 18 | -7.0425 | 0.7498 | 1.89286 / 20.36 | element 10 |
| 19 | -11.7808 | 3.2973 | air |  |
| 20 | infinity | 2.4311 | 1.89286 / 20.36 | element 11 |
| 21 | -22.0672 | 4 | air |  |
| 22 | infinity | 1 | 1.5168 / 64.2 |  |
| 23 | infinity | 2 | air |  |
| 24 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 25 | infinity | 0.3385 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.23 | mm | 0.0329 | printed | TABLE-US-00030 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.33 | mm | 0.0293 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
