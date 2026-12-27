# Camera lens, 6 elements, 1.61 mm

- lens: US9019634B2/example-1
- source: US9019634B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.61
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 1.61 mm.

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
| 1 | 20.2481 | 1.8974 | 1.883 / 40.8 | element 1 |
| 2 | 5.8769 | 3.34841 | air |  |
| 3 | -56.4108 | 1.04999 | 1.5339 / 55.9 | element 2 |
| 4 | 2.0915 | 2.76457 | air |  |
| 5 | -222.3832 | 2.59243 | 1.614 / 25.5 | element 3 |
| 6 | -5.5992 | 0.70727 | air |  |
| 7 | infinity | 0.32722 | air | stop |
| 8 | 4.7343 | 2.76957 | 1.6228 / 57.1 | element 4 |
| 9 | -5.1156 | 0.63032 | air |  |
| 10 | -3.8731 | 1.00159 | 1.9229 / 18.9 | element 5 |
| 11 | 18.0622 | 0.27837 | air |  |
| 12 | 4.5152 | 2.26606 | 1.5339 / 55.9 | element 6 |
| 13 | -3.1308 | 0.75 | air |  |
| 14 | infinity | 0.75 | 1.5168 / 64.2 |  |
| 15 | infinity | 1.84637 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.61 | mm | 0.00644 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
