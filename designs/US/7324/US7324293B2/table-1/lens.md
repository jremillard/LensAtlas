# Camera lens, 8 elements, 20.6 mm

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
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PENTAX Corporation from the patent "Wide-angle lens system". It has 8 elements with
spherical surfaces only. The focal length is 20.6 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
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
| 8 | -117.039 | 4.28 | air |  |
| 9 | 345.109 | 2.92 | 1.54026 / 46.4 | element 5 |
| 10 | -10.178 | 1 | 1.80699 / 28.7 | element 6 |
| 11 | 36.388 | 0.82 | air |  |
| 12 | -130.278 | 2.79 | 1.497 / 81.6 | element 7 |
| 13 | -10.689 | 0.1 | air |  |
| 14 | -236.485 | 2.11 | 1.71345 / 54.5 | element 8 |
| 15 | -20.38 | 37.807443 | air | to the image |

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
