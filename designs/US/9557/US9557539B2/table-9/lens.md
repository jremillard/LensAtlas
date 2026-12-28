# Camera lens, 9 elements, 20 mm, f/2.8

- lens: US9557539B2/table-9
- source: US9557539B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20
- f_number: 2.8
- half_field_deg: 14.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Fixed focal-length lens system". It
has 9 elements with spherical surfaces only. The focal length is 20 mm at f/2.8, with a half field
of 14.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.963 | 1 | 1.62041 / 60.3 | element 1 |
| 2 | 11.203 | 6.606 | air |  |
| 3 | 14.561 | 3.018 | 1.7725 / 49.6 | element 2 |
| 4 | -55.473 | 0.1 | air |  |
| 5 | 16.848 | 2.111 | 1.7725 / 49.6 | element 3 |
| 6 | 26.541 | 1.142 | air |  |
| 7 | -53.663 | 1 | 1.6134 / 44.3 | element 4 |
| 8 | 8.768 | 2.964 | air |  |
| 9 | -8.646 | 1 | 1.54814 / 45.8 | element 5 |
| 10 | 12.764 | 3.301 | 1.43875 / 95 | element 6 |
| 11 | -9.766 | 0.1 | air |  |
| 12 | 23.472 | 2.584 | 1.618 / 63.4 | element 7 |
| 13 | -19.071 | 1.8 | air |  |
| 14 | infinity | 2.1 | air | stop |
| 15 | 68.674 | 1 | 1.60342 / 38 | element 8 |
| 16 | 12.356 | 2.132 | air |  |
| 17 | 13.953 | 3.008 | 1.62041 / 60.3 | element 9 |
| 18 | -262.977 | 12.984 | air |  |
| 19 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 20 | infinity | 0.996668 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.3 deg | 5 | mm | 0.1 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
