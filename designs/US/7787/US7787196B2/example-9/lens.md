# Camera lens, 6 elements, 12.2 mm, f/2

- lens: US7787196B2/example-9
- source: US7787196B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.2
- f_number: 2
- half_field_deg: 17.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 12.2 mm at f/2, with a half field of 17.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 7.26 | 2.79 | 1.8348 / 42.7 | element 1 |
| 3 | 30.67 | 0.8 | air |  |
| 4 | -13.13 | 2.36 | 1.883 / 40.8 | element 2 |
| 5 | -6.4 | 2 | 1.9229 / 18.9 | element 3 |
| 6 | -11.65 | 0.14 | air |  |
| 7 | 19.26 | 2.63 | 1.8348 / 42.7 | element 4 |
| 8 | -124.62 | 1.31 | air |  |
| 9 | -4.76 | 0.91 | 1.8467 / 23.8 | element 5 |
| 10 | -19.92 | 1.38 | 1.7725 / 49.6 | element 6 |
| 11 | -10.98 | 1.28 | air |  |
| 12 | infinity | 0.9 | 1.5231 / 54.5 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.87 | mm | 0.0115 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
