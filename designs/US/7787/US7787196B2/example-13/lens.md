# Camera lens, 5 elements, 12 mm, f/2

- lens: US7787196B2/example-13
- source: US7787196B2
- example: Example 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12
- f_number: 2
- half_field_deg: 17.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements with spherical surfaces only. The focal length is 12 mm at f/2, with a half field of 17.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.47 | 3.31 | 1.8348 / 42.7 | element 1 |
| 2 | 53.23 | 0.53 | air |  |
| 3 | infinity | 0.68 | air | stop |
| 4 | -8.21 | 1.25 | 1.7174 / 29.5 | element 2 |
| 5 | 5.35 | 4.11 | 1.8348 / 42.7 | element 3 |
| 6 | -10.16 | 0.15 | air |  |
| 7 | 14.85 | 2 | 1.8348 / 42.7 | element 4 |
| 8 | -40.08 | 1.24 | air |  |
| 9 | -6.38 | 1.92 | 1.7215 / 29.2 | element 5 |
| 10 | -81.23 | 2.53 | air |  |
| 11 | infinity | 1 | 1.5168 / 64.2 |  |
| 12 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.19 | mm | 0.0168 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf` (calculated 4.21528): printed Bf 4.19 equals the table spaces; paraxial
  focus of the rounded data is 4.215.
