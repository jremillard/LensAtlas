# Camera lens, 22 elements, 72.08 mm, f/4.6

- lens: US11287620B2/table-9
- source: US11287620B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.08
- f_number: 4.6
- half_field_deg: 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, lens barrel, and imaging
device". It has 22 elements with spherical surfaces only. The focal length is 72.08 mm at f/4.6,
with a half field of 16.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.417 | 4.05 | 1.48749 / 70.2 | element 1 |
| 2 | -1822.306 | 0.2 | air |  |
| 3 | 95.344 | 1.95 | 1.738 / 32.3 | element 2 |
| 4 | 59.003 | 7.42 | 1.497 / 81.6 | element 3 |
| 5 | 4141.382 | 2.95 | air |  |
| 6 | 98.011 | 1.34 | 1.738 / 32.3 | element 4 |
| 7 | 65.395 | 4 | 1.6516 / 58.5 | element 5 |
| 8 | -1355.397 | 3 | air |  |
| 9 | -209.666 | 1 | 1.6516 / 58.5 | element 6 |
| 10 | 23.388 | 1.4 | air |  |
| 11 | 23.552 | 2.6 | 1.80518 / 25.4 | element 7 |
| 12 | 37.887 | 16.46 | air |  |
| 13 | -149.496 | 1 | 1.95375 / 32.3 | element 8 |
| 14 | 108.565 | 2 | air |  |
| 15 | -90.953 | 1.2 | 1.804 / 46.5 | element 9 |
| 16 | 40.982 | 2.4 | 1.8081 / 22.8 | element 10 |
| 17 | 853.949 | 24.079 | air |  |
| 18 | infinity | 2 | air | stop |
| 19 | 63.174 | 3.93 | 1.804 / 46.5 | element 11 |
| 20 | -84.994 | 0.2 | air |  |
| 21 | 48.043 | 5.26 | 1.59522 / 67.7 | element 12 |
| 22 | -43.499 | 1.2 | 2.00069 / 25.5 | element 13 |
| 23 | -376.671 | 4.659 | air |  |
| 24 | -110.331 | 1 | 1.90366 / 31.3 | element 14 |
| 25 | 110.962 | 1.28 | air |  |
| 26 | 71.711 | 3.04 | 1.5941 / 60.5 | element 15 |
| 27 | -224.85 | 0.2 | air |  |
| 28 | 58.111 | 3 | 1.804 / 46.5 | element 16 |
| 29 | -261.671 | 2 | air |  |
| 30 | -279.636 | 1.8 | 1.80518 / 25.4 | element 17 |
| 31 | -50.194 | 1.2 | air |  |
| 32 | -46.652 | 0.95 | 1.7725 / 49.6 | element 18 |
| 33 | 45.68 | 28.918 | air |  |
| 34 | 109.803 | 6.56 | 1.60342 / 38 | element 19 |
| 35 | -22.102 | 1.2 | 1.91082 / 35.2 | element 20 |
| 36 | -56.098 | 2.515 | air |  |
| 37 | -27.654 | 1.15 | 1.83481 / 42.7 | element 21 |
| 38 | -93.015 | 0.2 | air |  |
| 39 | 5565.113 | 3.9 | 1.64769 / 33.8 | element 22 |
| 40 | -53.577 | 38.256 | air |  |
| 41 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 42 | infinity | 0.996558 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.08 | mm | 0.288 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 40.25 | mm | 0.161 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.5 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
