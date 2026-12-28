# Camera lens, 20 elements, 72.08 mm, f/4.5

- lens: US11287620B2/table-42
- source: US11287620B2
- example: Table 42, TABLE-US-00042 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.08
- f_number: 4.5
- half_field_deg: 16.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, lens barrel, and imaging
device". It has 20 elements with spherical surfaces only. The focal length is 72.08 mm at f/4.5,
with a half field of 16.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.809 | 4.9 | 1.51823 / 59 | element 1 |
| 2 | infinity | 0.2 | air |  |
| 3 | 120.285 | 1.95 | 1.65412 / 39.7 | element 2 |
| 4 | 52 | 7.5 | 1.43875 / 95 | element 3 |
| 5 | 654.604 | 2.95 | air |  |
| 6 | 67.375 | 1.38 | 1.8919 / 37.1 | element 4 |
| 7 | 33.851 | 7 | 1.6968 / 55.5 | element 5 |
| 8 | -497.901 | 2 | air |  |
| 9 | -200.377 | 1 | 1.804 / 46.5 | element 6 |
| 10 | 26.188 | 1.4 | air |  |
| 11 | 26.808 | 2.4 | 1.84666 / 23.8 | element 7 |
| 12 | 50 | 16.46 | air |  |
| 13 | -97.764 | 1 | 1.72916 / 54.1 | element 8 |
| 14 | 38.712 | 2.9 | 1.85478 / 24.8 | element 9 |
| 15 | 207.147 | 2 | air |  |
| 16 | -60.093 | 1 | 1.7725 / 49.6 | element 10 |
| 17 | -36895.611 | 27.294 | air |  |
| 18 | infinity | 2 | air | stop |
| 19 | 96.048 | 2.43 | 1.804 / 46.5 | element 11 |
| 20 | -128.585 | 0.2 | air |  |
| 21 | 47.142 | 5.17 | 1.53775 / 74.7 | element 12 |
| 22 | -58.053 | 1.2 | 2.001 / 29.1 | element 13 |
| 23 | -309.281 | 18.502 | air |  |
| 24 | 79.885 | 1.2 | 2.001 / 29.1 | element 14 |
| 25 | 30.245 | 4.4 | 1.497 / 81.6 | element 15 |
| 26 | -96.418 | 0.2 | air |  |
| 27 | 47.399 | 3 | 1.83481 / 42.7 | element 16 |
| 28 | 154.412 | 12 | air |  |
| 29 | -183.762 | 2.5 | 1.85478 / 24.8 | element 17 |
| 30 | -27.067 | 1 | 1.804 / 46.5 | element 18 |
| 31 | 37.271 | 7.062 | air |  |
| 32 | 145.885 | 3.4 | 1.80518 / 25.4 | element 19 |
| 33 | -108.356 | 3.871 | air |  |
| 34 | -37.83 | 1.2 | 1.98613 / 16.5 | element 20 |
| 35 | -52.287 | 38.634 | air |  |
| 36 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 37 | infinity | 0.998298 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.08 | mm | 0.288 | printed | TABLE-US-00042 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 40.62 | mm | 0.162 | printed | TABLE-US-00042 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.6 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00042 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
