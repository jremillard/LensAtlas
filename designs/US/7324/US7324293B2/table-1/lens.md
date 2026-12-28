# Camera lens, 8 elements, 20.6 mm, f/3.3

- lens: US7324293B2/table-1
- source: US7324293B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.6
- f_number: 3.3
- half_field_deg: 35.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Corporation from the patent "Wide-angle lens system". It has 8 elements with
spherical surfaces only. The focal length is 20.6 mm at f/3.3, with a half field of 35.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.251 | 2.51 | 1.58667 / 55.1 | element 1 |
| 2 | 176.873 | 0.1 | air |  |
| 3 | 16.734 | 1.2 | 1.80015 / 47 | element 2 |
| 4 | 7.655 | 3.37 | air |  |
| 5 | 34.173 | 1.2 | 1.804 / 46.6 | element 3 |
| 6 | 10.493 | 3.56 | air |  |
| 7 | 16.332 | 3.24 | 1.79614 / 25.4 | element 4 |
| 8 | -117.039 | 2.79 | air |  |
| 9 | infinity | 1.49 | air | stop in the patent, stop |
| 10 | 345.109 | 2.92 | 1.54026 / 46.4 | 9 in the patent, element 5 |
| 11 | -10.178 | 1 | 1.80699 / 28.7 | 10 in the patent, element 6 |
| 12 | 36.388 | 0.82 | air | 11 in the patent |
| 13 | -130.278 | 2.79 | 1.497 / 81.6 | 12 in the patent, element 7 |
| 14 | -10.689 | 0.1 | air | 13 in the patent |
| 15 | -236.485 | 2.11 | 1.71345 / 54.5 | 14 in the patent, element 8 |
| 16 | -20.38 | 37.807443 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.6 | mm | 0.0824 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 37.8 | mm | 0.151 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  number of surfaces.
