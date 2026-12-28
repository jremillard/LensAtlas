# Camera lens, 25 elements, 72.08 mm, f/2.9

- lens: US11287620B2/table-21
- source: US11287620B2
- example: Table 21, TABLE-US-00021 in text.md
- type: camera lens
- elements: 25
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 72.08
- f_number: 2.9
- half_field_deg: 16.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Zoom lens system, lens barrel, and imaging
device". It has 25 elements with spherical surfaces only. The focal length is 72.08 mm at f/2.9,
with a half field of 16.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 25.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 211.989 | 2.71 | 1.85478 / 24.8 | element 1 |
| 2 | 99.937 | 0.98 | air |  |
| 3 | 119.824 | 7.8 | 1.497 / 81.6 | element 2 |
| 4 | -1695.428 | 0.2 | air |  |
| 5 | 87.128 | 8.6 | 1.72916 / 54.1 | element 3 |
| 6 | 1485.614 | 1.2 | air |  |
| 7 | 74.974 | 2.07 | 1.738 / 32.3 | element 4 |
| 8 | 47.595 | 2.41 | air |  |
| 9 | 64.981 | 8.7 | 1.61997 / 63.9 | element 5 |
| 10 | 595.83 | 2 | air |  |
| 11 | -839.107 | 1.5 | 1.788 / 47.4 | element 6 |
| 12 | 34.909 | 2 | air |  |
| 13 | 35.588 | 3.5 | 1.8081 / 22.8 | element 7 |
| 14 | 63.361 | 16.7 | air |  |
| 15 | -95.248 | 1.32 | 1.804 / 46.6 | element 8 |
| 16 | 111.987 | 4.5 | air |  |
| 17 | -64.408 | 1.37 | 1.618 / 63.4 | element 9 |
| 18 | 149.839 | 4.6 | 2.0509 / 26.9 | element 10 |
| 19 | -157.19 | 40.743 | air |  |
| 20 | 301.713 | 3.08 | 1.90043 / 37.4 | element 11 |
| 21 | -250.285 | 0.2 | air |  |
| 22 | -565.98 | 7.16 | 1.497 / 81.6 | element 12 |
| 23 | -46.079 | 1.53 | 2.001 / 29.1 | element 13 |
| 24 | -75.606 | 9.075 | air |  |
| 25 | infinity | 2.4 | air | stop |
| 26 | 81.83 | 1.51 | 1.90366 / 31.3 | element 14 |
| 27 | 40.84 | 7.5 | 1.497 / 81.6 | element 15 |
| 28 | -459.366 | 0.5 | air |  |
| 29 | 43.465 | 4.6 | 1.85025 / 30 | element 16 |
| 30 | 81.416 | 3.62 | air |  |
| 31 | 76.442 | 5.8 | 1.5941 / 60.5 | element 17 |
| 32 | 173.707 | 1.39 | 1.90366 / 31.3 | element 18 |
| 33 | 53.463 | 5.99 | air |  |
| 34 | 73.105 | 5.24 | 1.755 / 52.3 | element 19 |
| 35 | -158.062 | 1.8 | air |  |
| 36 | 258.881 | 4 | 1.84666 / 23.8 | element 20 |
| 37 | -114.093 | 1.23 | 1.61405 / 55 | element 21 |
| 38 | 31.643 | 6.5 | air |  |
| 39 | -59.612 | 1.14 | 1.50137 / 56.4 | element 22 |
| 40 | -1064.653 | 3.6 | air |  |
| 41 | 91.538 | 4.96 | 1.67003 / 47.3 | element 23 |
| 42 | -118.728 | 1.58 | air |  |
| 43 | -311.03 | 6.88 | 1.6485 / 53 | element 24 |
| 44 | -26.359 | 1.24 | 2.001 / 29.1 | element 25 |
| 45 | -91.199 | 50.757 | air |  |
| 46 | infinity | 1.5 | 1.5168 / 64.2 |  |
| 47 | infinity | 0.998234 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 72.08 | mm | 0.288 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 52.75 | mm | 0.211 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.5 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
