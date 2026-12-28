# Camera lens, 6 elements, 11.9 mm, f/2

- lens: US7787196B2/example-11
- source: US7787196B2
- example: Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.9
- f_number: 2
- half_field_deg: 17.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 11.9 mm at f/2, with a half field of 17.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.68 | 2.9 | 1.755 / 52.3 | element 1 |
| 2 | -27.45 | 0.3 | air |  |
| 3 | infinity | 0.5 | air | stop |
| 4 | -7.23 | 2.15 | 1.62 / 36.3 | element 2 |
| 5 | 5.45 | 3.4 | 1.8348 / 42.7 | element 3 |
| 6 | -8.55 | 0.14 | air |  |
| 7 | 22.45 | 1.89 | 1.8348 / 42.7 | element 4 |
| 8 | 71.46 | 0.98 | air |  |
| 9 | -4.56 | 0.91 | 1.9229 / 18.9 | element 5 |
| 10 | -11.46 | 1.67 | 1.883 / 40.8 | element 6 |
| 11 | -10.98 | 2.27 | air |  |
| 12 | infinity | 0.9 | 1.5231 / 54.5 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.9 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.86 | mm | 0.0154 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
