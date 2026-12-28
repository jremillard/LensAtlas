# Camera lens, 10 elements, 22 mm, f/2.8

- lens: US9557539B2/table-3
- source: US9557539B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22
- f_number: 2.8
- half_field_deg: 12.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH IMAGING COMPANY, LTD. from the patent "Fixed focal-length lens system". It
has 10 elements with spherical surfaces only. The focal length is 22 mm at f/2.8, with a half field
of 12.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.272 | 1 | 1.56384 / 60.7 | element 1 |
| 2 | 13.043 | 3.631 | air |  |
| 3 | 19.288 | 3.399 | 1.7725 / 49.6 | element 2 |
| 4 | -41.615 | 0.261 | air |  |
| 5 | 13.95 | 1.979 | 1.7725 / 49.6 | element 3 |
| 6 | 18.983 | 1.917 | air |  |
| 7 | -74.991 | 1 | 1.6134 / 44.3 | element 4 |
| 8 | 8.971 | 3.21 | air |  |
| 9 | -8.275 | 1 | 1.6134 / 44.3 | element 5 |
| 10 | 32.585 | 2.721 | 1.497 / 81.6 | element 6 |
| 11 | -12.389 | 0.1 | air |  |
| 12 | 71.065 | 3.122 | 1.43875 / 95 | element 7 |
| 13 | -12.682 | 0.1 | air |  |
| 14 | 34.209 | 3.012 | 1.497 / 81.6 | element 8 |
| 15 | -26.316 | 1.8 | air |  |
| 16 | infinity | 2.586 | air | stop |
| 17 | 47.168 | 1.662 | 1.65412 / 39.7 | element 9 |
| 18 | 15.387 | 2.712 | air |  |
| 19 | 24.367 | 1.753 | 1.816 / 46.6 | element 10 |
| 20 | 184.031 | 12.78 | air |  |
| 21 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 22 | infinity | 1.002974 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22 | mm | 0.088 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.9 deg | 5 | mm | 0.1 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
