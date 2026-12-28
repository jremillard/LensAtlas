# Camera lens, 12 elements, 35.077 mm, f/1.8

- lens: US9851530B2/example-4
- source: US9851530B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.077
- f_number: 1.8
- half_field_deg: 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements with spherical surfaces only. The focal length is 35.077 mm at f/1.8, with a half field
of 13.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 400.53646 | 2.675 | 1.72916 / 54.68 | element 1 |
| 2 | -102.34406 | 0.1 | air |  |
| 3 | 24.5319 | 1.8 | 1.80518 / 25.42 | element 2 |
| 4 | 16.79657 | 2.813 | air |  |
| 5 | 17.97072 | 4.933 | 1.89286 / 20.36 | element 3 |
| 6 | 20.80446 | 4.668 | air |  |
| 7 | infinity | 2.885 | air | stop |
| 8 | -43.14742 | 1 | 1.84666 / 23.78 | element 4 |
| 9 | 47.19294 | 4.026 | air |  |
| 10 | -12.91769 | 1.786 | 1.84666 / 23.78 | element 5 |
| 11 | 219.83066 | 5.518 | 1.755 / 52.32 | element 6 |
| 12 | -19.14539 | 0.1 | air |  |
| 13 | -892.12301 | 3.985 | 2.00272 / 19.32 | element 7 |
| 14 | -33.95609 | 12.883 | air |  |
| 15 | 31.38914 | 6.637 | 1.497 / 81.61 | element 8 |
| 16 | -45.24738 | 1.32 | 1.9165 / 31.6 | element 9 |
| 17 | -117.53862 | 16.58 | air |  |
| 18 | 34.91355 | 2.455 | 1.9165 / 31.6 | element 10 |
| 19 | 16.88075 | 6.273 | 1.497 / 81.54 | element 11 |
| 20 | 307.01101 | 2 | air |  |
| 21 | 42.37804 | 3 | 1.51633 / 64.14 | element 12 |
| 22 | 150.8905 | 2 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | 15.335 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.077 | mm | 0.14 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
