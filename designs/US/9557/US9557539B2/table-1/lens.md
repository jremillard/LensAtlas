# Camera lens, 10 elements, 18 mm, f/2.8

- lens: US9557539B2/table-1
- source: US9557539B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18
- f_number: 2.8
- half_field_deg: 15.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Fixed focal-length lens system". It
has 10 elements with spherical surfaces only. The focal length is 18 mm at f/2.8, with a half field
of 15.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.279 | 1 | 1.497 / 81.6 | element 1 |
| 2 | 12.089 | 5.404 | air |  |
| 3 | 19.009 | 3.287 | 1.72916 / 54.7 | element 2 |
| 4 | -34.417 | 0.1 | air |  |
| 5 | 13.573 | 2.073 | 1.816 / 46.6 | element 3 |
| 6 | 19.915 | 1.786 | air |  |
| 7 | -52.24 | 1 | 1.6134 / 44.3 | element 4 |
| 8 | 8.724 | 3.221 | air |  |
| 9 | -8.863 | 1 | 1.6134 / 44.3 | element 5 |
| 10 | 24.506 | 2.789 | 1.497 / 81.6 | element 6 |
| 11 | -13.22 | 0.1 | air |  |
| 12 | 60.224 | 2.568 | 1.43875 / 95 | element 7 |
| 13 | -13.295 | 0.1 | air |  |
| 14 | 32.652 | 2.485 | 1.43875 / 95 | element 8 |
| 15 | -21.88 | 1.8 | air |  |
| 16 | infinity | 2.2 | air | stop |
| 17 | 51.961 | 1 | 1.65412 / 39.7 | element 9 |
| 18 | 15.785 | 0.859 | air |  |
| 19 | 19.813 | 2.618 | 1.7725 / 49.6 | element 10 |
| 20 | 348.818 | 13.259 | air |  |
| 21 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.000865 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.072 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.8 deg | 5 | mm | 0.1 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
