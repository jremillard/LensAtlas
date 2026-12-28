# Camera lens, 6 elements, 8.11 mm, f/2

- lens: US8054562B2/example-3
- source: US8054562B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.11
- f_number: 2
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 8.11 mm at f/2, with a half field of 25
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.56 | 1.2 | 1.5168 / 64.2 | element 1 |
| 2 | 3.96 | 0.88 | air |  |
| 3 | 8.23 | 3.55 | 1.834 / 37.2 | element 2 |
| 4 | -41.19 | 0.68 | air |  |
| 5 | infinity | 0.55 | air | stop |
| 6 | -12.89 | 1.18 | 1.9229 / 18.9 | element 3 |
| 7 | 14.86 | 0.27 | air |  |
| 8 | 20.44 | 3.05 | 1.8348 / 42.7 | element 4 |
| 9 | -6.28 | 0.14 | air |  |
| 10 | 13.88 | 4.07 | 1.8348 / 42.7 | element 5 |
| 11 | -14.49 | 0.41 | air |  |
| 12 | -8.36 | 1.46 | 1.7847 / 26.3 | element 6 |
| 13 | 23.34 | 2.65 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.11 | mm | 0.0324 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.3 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
