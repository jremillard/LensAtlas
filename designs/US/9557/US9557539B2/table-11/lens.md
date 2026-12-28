# Camera lens, 10 elements, 20 mm, f/2.8

- lens: US9557539B2/table-11
- source: US9557539B2
- example: Table 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 2.8
- half_field_deg: 14.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Fixed focal-length lens system". It
has 10 elements with spherical surfaces only. The focal length is 20 mm at f/2.8, with a half field
of 14.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.438 | 1 | 1.48749 / 70.2 | element 1 |
| 2 | 12.873 | 4.776 | air |  |
| 3 | 19.323 | 3.835 | 1.741 / 52.7 | element 2 |
| 4 | -39.441 | 0.333 | air |  |
| 5 | 13.958 | 1.935 | 1.816 / 46.6 | element 3 |
| 6 | 18.048 | 1.749 | air |  |
| 7 | -48.952 | 1 | 1.6131 / 44.4 | element 4 |
| 8 | 9.756 | 2.892 | air |  |
| 9 | -8.385 | 1 | 1.6131 / 44.4 | element 5 |
| 10 | 18.153 | 2.833 | 1.497 / 81.6 | element 6 |
| 11 | -13.057 | 0.1 | air |  |
| 12 | 62.807 | 2.824 | 1.497 / 81.6 | element 7 |
| 13 | -14.128 | 0.1 | air |  |
| 14 | 41.312 | 2.595 | 1.497 / 81.6 | element 8 |
| 15 | -23.712 | 1.8 | air |  |
| 16 | infinity | 2.277 | air | stop |
| 17 | 45.872 | 1.14 | 1.65412 / 39.7 | element 9 |
| 18 | 15.6 | 0.92 | air |  |
| 19 | 22.515 | 2.103 | 1.7725 / 49.6 | element 10 |
| 20 | 332.369 | 13.539 | air |  |
| 21 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.00091 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.2 deg | 5 | mm | 0.1 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
