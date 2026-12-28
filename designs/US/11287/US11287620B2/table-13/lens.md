# Camera lens, 19 elements, 72.08 mm, f/4.6

- lens: US11287620B2/table-13
- source: US11287620B2
- example: Table 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.08
- f_number: 4.6
- half_field_deg: 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, lens barrel, and imaging
device". It has 19 elements with spherical surfaces only. The focal length is 72.08 mm at f/4.6,
with a half field of 17.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.549 | 5.4 | 1.48749 / 70.2 | element 1 |
| 2 | infinity | 0.2 | air |  |
| 3 | 93.98 | 1.95 | 1.834 / 37.2 | element 2 |
| 4 | 54.009 | 8.1 | 1.497 / 81.6 | element 3 |
| 5 | 538.374 | 2.95 | air |  |
| 6 | 71.512 | 5.59 | 1.51823 / 59 | element 4 |
| 7 | -98.08 | 1.38 | 1.95375 / 32.3 | element 5 |
| 8 | -194.492 | 2 | air |  |
| 9 | -230.444 | 1 | 1.755 / 52.3 | element 6 |
| 10 | 27.962 | 1.4 | air |  |
| 11 | 26.42 | 2.4 | 1.84666 / 23.8 | element 7 |
| 12 | 41.166 | 12.183 | air |  |
| 13 | -67.46 | 1 | 1.788 / 47.4 | element 8 |
| 14 | 38.494 | 2.9 | 1.85478 / 24.8 | element 9 |
| 15 | 427.561 | 2 | air |  |
| 16 | -83.084 | 1 | 1.83481 / 42.7 | element 10 |
| 17 | 873.197 | 26.445 | air |  |
| 18 | infinity | 2 | air | stop |
| 19 | 127.859 | 2.93 | 1.804 / 46.5 | element 11 |
| 20 | -88.194 | 0.2 | air |  |
| 21 | 51.974 | 5.17 | 1.497 / 81.6 | element 12 |
| 22 | -44.897 | 1.2 | 1.90366 / 31.3 | element 13 |
| 23 | -162.261 | 20.007 | air |  |
| 24 | 81.995 | 1.2 | 2.001 / 29.1 | element 14 |
| 25 | 35.316 | 5 | 1.48749 / 70.2 | element 15 |
| 26 | -133.881 | 0.2 | air |  |
| 27 | 52.803 | 2 | 1.90043 / 37.4 | element 16 |
| 28 | 336.536 | 5 | air |  |
| 29 | 111.476 | 1 | 1.66672 / 48.3 | element 17 |
| 30 | 30.261 | 27.189 | air |  |
| 31 | -37.239 | 1.2 | 1.48749 / 70.2 | element 18 |
| 32 | 70.193 | 5.55 | 1.762 / 40.1 | element 19 |
| 33 | -87.277 | 33.975 | air |  |
| 34 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 35 | infinity | 0.999635 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.08 | mm | 0.288 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 35.96 | mm | 0.144 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.2 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
