# Camera lens, 5 elements, 15.5 mm, f/2

- lens: US7787196B2/example-14
- source: US7787196B2
- example: Example 14, TABLE-US-00014 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.5
- f_number: 2
- half_field_deg: 13.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 15.5 mm at f/2, with a half field of 13.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.51 | 3.55 | 1.755 / 52.3 | element 1 |
| 2 | 20.1 | 0.36 | air |  |
| 3 | infinity | 0.5 | air | stop |
| 4 | -15.36 | 0.61 | 1.8467 / 23.8 | element 2 |
| 5 | 13 | 3.4 | 1.8348 / 42.7 | element 3 |
| 6 | -15.61 | 0.15 | air |  |
| 7 | 19.84 | 3 | 1.755 / 52.3 | element 4 |
| 8 | 399.17 | 1.99 | air |  |
| 9 | -4.59 | 2.34 | 1.5814 / 40.7 | element 5 |
| 10 | -9.03 | 2.42 | air |  |
| 11 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 12 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.5 | mm | 0.062 | printed | TABLE-US-00014 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.01 | mm | 0.016 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
