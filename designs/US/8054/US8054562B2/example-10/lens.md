# Camera lens, 6 elements, 5.83 mm, f/2

- lens: US8054562B2/example-10
- source: US8054562B2
- example: Example 10, TABLE-US-00010 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.83
- f_number: 2
- half_field_deg: 28.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements with spherical surfaces only. The focal length is 5.83 mm at f/2, with a half field of 28.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.64 | 2 | 1.755 / 52.3 | element 1 |
| 2 | 3.17 | 1.24 | air |  |
| 3 | 7.24 | 2.6 | 1.8348 / 42.7 | element 2 |
| 4 | -11.19 | 0.6 | air |  |
| 5 | -6.95 | 0.8 | 1.7618 / 26.5 | element 3 |
| 6 | 6.95 | 0.35 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 17.96 | 2.8 | 1.755 / 52.3 | element 4 |
| 9 | -5.34 | 0.1 | air |  |
| 10 | 10.26 | 3.5 | 1.804 / 46.6 | element 5 |
| 11 | -8.06 | 0.99 | air |  |
| 12 | -6.04 | 0.8 | 1.9229 / 18.9 | element 6 |
| 13 | -69.44 | 1.69 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.83 | mm | 0.0233 | printed | TABLE-US-00010 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
