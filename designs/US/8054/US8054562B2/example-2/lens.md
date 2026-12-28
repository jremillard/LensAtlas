# Camera lens, 6 elements, 5.72 mm, f/1.5

- lens: US8054562B2/example-2
- source: US8054562B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.72
- f_number: 1.5
- half_field_deg: 27.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 5.72 mm at f/1.5, with a half field of
27.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 1 | 1.5168 / 64.2 | element 1 |
| 2 | 3.42 | 1.3 | air |  |
| 3 | 11.38 | 2.5 | 1.898 / 34 | element 2 |
| 4 | 799.93 | 0.75 | air |  |
| 5 | infinity | 1.05 | air | stop |
| 6 | -9.78 | 1.2 | 1.8467 / 23.8 | element 3 |
| 7 | 15.86 | 0.57 | air |  |
| 8 | 153.43 | 3 | 1.8348 / 42.7 | element 4 |
| 9 | -5.93 | 0.1 | air |  |
| 10 | 7.79 | 3.5 | 1.713 / 53.9 | element 5 |
| 11 | -9.08 | 0.2 | air |  |
| 12 | -8.56 | 0.8 | 1.9229 / 18.9 | element 6 |
| 13 | -171.6 | 4.34 | air |  |
| 14 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 15 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.72 | mm | 0.0229 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 5.8 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
