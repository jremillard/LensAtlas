# Camera lens, 10 elements, 20 mm, f/2.8

- lens: US9557539B2/table-5
- source: US9557539B2
- example: Table 5, TABLE-US-00005 in text.md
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
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.562 | 1 | 1.48749 / 70.2 | element 1 |
| 2 | 11.981 | 4.593 | air |  |
| 3 | 18.014 | 3.274 | 1.72916 / 54.7 | element 2 |
| 4 | -34.66 | 0.1 | air |  |
| 5 | 14.376 | 1.995 | 1.816 / 46.6 | element 3 |
| 6 | 21.603 | 1.765 | air |  |
| 7 | -48.22 | 1 | 1.6134 / 44.3 | element 4 |
| 8 | 9.158 | 1.361 | air |  |
| 9 | infinity | 1.4 | air | stop |
| 10 | -8.58 | 1 | 1.6134 / 44.3 | element 5 |
| 11 | 21.064 | 2.832 | 1.497 / 81.6 | element 6 |
| 12 | -13.049 | 0.1 | air |  |
| 13 | 85.505 | 3.224 | 1.497 / 81.6 | element 7 |
| 14 | -13.99 | 0.1 | air |  |
| 15 | 42.887 | 2.31 | 1.43875 / 95 | element 8 |
| 16 | -20.872 | 4 | air |  |
| 17 | 48.657 | 1 | 1.65412 / 39.7 | element 9 |
| 18 | 16.978 | 0.854 | air |  |
| 19 | 22.498 | 1.886 | 1.7432 / 49.3 | element 10 |
| 20 | 177.055 | 14.13 | air |  |
| 21 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.996216 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.2 deg | 5 | mm | 0.1 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
