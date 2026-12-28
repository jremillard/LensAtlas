# Camera lens, 6 elements, 7 mm, f/1.85

- lens: US8054562B2/example-1
- source: US8054562B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 1.85
- half_field_deg: 21.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 7 mm at f/1.85, with a half field of 21.3
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 1.5 | 1.5168 / 64.2 | element 1 |
| 2 | 3.42 | 0.65 | air |  |
| 3 | 5.49 | 2.72 | 1.8348 / 42.7 | element 2 |
| 4 | -30.44 | 0.5 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | -9.61 | 1 | 1.9229 / 18.9 | element 3 |
| 7 | 17.59 | 0.35 | air |  |
| 8 | -24.23 | 2.25 | 1.8348 / 42.7 | element 4 |
| 9 | -4.81 | 0.1 | air |  |
| 10 | 7.85 | 3 | 1.8348 / 42.7 | element 5 |
| 11 | -17.56 | 0.3 | air |  |
| 12 | -8.81 | 0.87 | 1.7847 / 26.3 | element 6 |
| 13 | 11.64 | 1.53 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
