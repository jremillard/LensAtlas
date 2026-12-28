# Camera lens, 25 elements, 72.08 mm, f/2.9

- lens: US11287620B2/table-29
- source: US11287620B2
- example: Table 29, TABLE-US-00029 in text.md
- type: camera lens
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.08
- f_number: 2.9
- half_field_deg: 16.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, lens barrel, and imaging
device". It has 25 elements with spherical surfaces only. The focal length is 72.08 mm at f/2.9,
with a half field of 16.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.46 | 2.7 | 1.85883 / 30 | element 1 |
| 2 | 66.915 | 13.71 | 1.5941 / 60.5 | element 2 |
| 3 | -1371.819 | 1.2 | air |  |
| 4 | 67.496 | 4.82 | 1.48749 / 70.2 | element 3 |
| 5 | 92.998 | 0.5 | air |  |
| 6 | 85.477 | 2.07 | 1.72047 / 34.7 | element 4 |
| 7 | 44.079 | 1.3 | air |  |
| 8 | 47 | 10.66 | 1.5941 / 60.5 | element 5 |
| 9 | 30296.049 | 2 | air |  |
| 10 | -504.435 | 1.37 | 1.7725 / 49.6 | element 6 |
| 11 | 33 | 4.3 | 1.84666 / 23.8 | element 7 |
| 12 | 54.479 | 17 | air |  |
| 13 | -152.165 | 1.33 | 1.90043 / 37.4 | element 8 |
| 14 | 69.197 | 4.5 | air |  |
| 15 | -95.66 | 1.43 | 1.497 / 81.6 | element 9 |
| 16 | 61.219 | 4.56 | 2.0509 / 26.9 | element 10 |
| 17 | 794.082 | 43.514 | air |  |
| 18 | infinity | 2.5 | air | stop |
| 19 | 450.007 | 5.61 | 1.90366 / 31.3 | element 11 |
| 20 | -83.998 | 0.2 | air |  |
| 21 | 115.169 | 9.32 | 1.497 / 81.6 | element 12 |
| 22 | -51.093 | 1.63 | 2.001 / 29.1 | element 13 |
| 23 | -531.092 | 27.812 | air |  |
| 24 | 63.003 | 5.88 | 1.91082 / 35.2 | element 14 |
| 25 | -1550.091 | 0.2 | air |  |
| 26 | -6787.793 | 1.22 | 1.90366 / 31.3 | element 15 |
| 27 | 41.335 | 9.69 | 1.53775 / 74.7 | element 16 |
| 28 | -109.863 | 1.7 | air |  |
| 29 | 38.816 | 6.5 | 1.497 / 81.6 | element 17 |
| 30 | -94.506 | 1.26 | 1.90366 / 31.3 | element 18 |
| 31 | 41.448 | 4.14 | air |  |
| 32 | 53.883 | 5.77 | 1.90366 / 31.3 | element 19 |
| 33 | -111.107 | 1.8 | air |  |
| 34 | 258 | 3.6 | 1.84666 / 23.8 | element 20 |
| 35 | -65.396 | 1.15 | 1.6516 / 58.5 | element 21 |
| 36 | 27.068 | 7.5 | air |  |
| 37 | -33.923 | 1.13 | 1.6516 / 58.5 | element 22 |
| 38 | -55.833 | 2.6 | air |  |
| 39 | 96.283 | 4.67 | 1.7552 / 27.5 | element 23 |
| 40 | -61.974 | 2 | air |  |
| 41 | 224.495 | 5.46 | 1.51633 / 64.1 | element 24 |
| 42 | -30.52 | 1.32 | 2.001 / 29.1 | element 25 |
| 43 | 217.587 | 29.767 | air |  |
| 44 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 45 | infinity | 1.002071 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.08 | mm | 0.288 | printed | TABLE-US-00029 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 31.76 | mm | 0.127 | printed | TABLE-US-00029 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.4 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
