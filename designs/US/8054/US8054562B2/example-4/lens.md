# Camera lens, 6 elements, 8.17 mm, f/2

- lens: US8054562B2/example-4
- source: US8054562B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.17
- f_number: 2
- half_field_deg: 24.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 8.17 mm at f/2, with a half field of 24.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.56 | 1.2 | 1.5168 / 64.2 | element 1 |
| 2 | 4.1 | 0.73 | air |  |
| 3 | 6.34 | 3 | 1.834 / 37.2 | element 2 |
| 4 | -62.45 | 0.68 | air |  |
| 5 | infinity | 0.54 | air | stop |
| 6 | -19.5 | 1 | 1.9229 / 18.9 | element 3 |
| 7 | 12.89 | 0.4 | air |  |
| 8 | -23.84 | 3.05 | 1.8348 / 42.7 | element 4 |
| 9 | -5.88 | 0.14 | air |  |
| 10 | 9.72 | 3.71 | 1.8348 / 42.7 | element 5 |
| 11 | -11.19 | 1.5 | 1.7847 / 26.3 | element 6 |
| 12 | 11.6 | 2.66 | air |  |
| 13 | infinity | 1 | 1.5168 / 64.2 |  |
| 14 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.17 | mm | 0.0327 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
