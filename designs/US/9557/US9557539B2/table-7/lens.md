# Camera lens, 10 elements, 20 mm, f/2.8

- lens: US9557539B2/table-7
- source: US9557539B2
- example: Table 7, TABLE-US-00007 in text.md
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
| 1 | 49.997 | 1 | 1.48749 / 70.2 | element 1 |
| 2 | 11.79 | 4.904 | air |  |
| 3 | 19.484 | 3.061 | 1.741 / 52.7 | element 2 |
| 4 | -34.537 | 0.103 | air |  |
| 5 | 13.653 | 2.027 | 1.816 / 46.6 | element 3 |
| 6 | 18.584 | 1.711 | air |  |
| 7 | -54.876 | 1 | 1.6131 / 44.4 | element 4 |
| 8 | 9.175 | 2.976 | air |  |
| 9 | -8.572 | 1 | 1.6131 / 44.4 | element 5 |
| 10 | 32.812 | 2.821 | 1.497 / 81.6 | element 6 |
| 11 | -12.593 | 0.153 | air |  |
| 12 | 84.638 | 2.688 | 1.435 / 95 | element 7 |
| 13 | -13.078 | 0.1 | air |  |
| 14 | 36.61 | 2.533 | 1.43875 / 95 | element 8 |
| 15 | -21.582 | 1.8 | air |  |
| 16 | infinity | 2.209 | air | stop |
| 17 | 45.603 | 1.395 | 1.65412 / 39.7 | element 9 |
| 18 | 16.441 | 1.385 | air |  |
| 19 | 22.314 | 2.09 | 1.7725 / 49.6 | element 10 |
| 20 | 156.779 | 13.795 | air |  |
| 21 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.000996 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.2 deg | 5 | mm | 0.1 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
