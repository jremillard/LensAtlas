# Camera lens, 22 elements, 50.794 mm, f/2.75

- lens: US10274698B2/example-9
- source: US10274698B2
- example: Example 9, TABLE-US-00025 in text.md
- type: camera lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.794
- f_number: 2.75
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 22
elements with spherical surfaces only. The focal length is 50.794 mm at f/2.75, with a half field of
16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 363.08525 | 2.3 | 1.788 / 47.37 | element 1 |
| 2 | 101.66332 | 0.12 | air |  |
| 3 | 62.02877 | 2.887 | 1.92286 / 18.9 | element 2 |
| 4 | 83.96452 | 6.776 | air |  |
| 5 | -135.22234 | 2.1 | 1.51633 / 64.14 | element 3 |
| 6 | 114.55233 | 1.776 | air |  |
| 7 | 170.96905 | 6.681 | 1.43875 / 94.66 | element 4 |
| 8 | -96.47431 | 10.347 | air |  |
| 9 | 114.86379 | 2.2 | 1.80518 / 25.42 | element 5 |
| 10 | 48.32907 | 9.736 | 1.43875 / 94.66 | element 6 |
| 11 | -322.37322 | 0.119 | air |  |
| 12 | 54.82629 | 6.007 | 1.7725 / 49.6 | element 7 |
| 13 | 221.17636 | 7.308 | air |  |
| 14 | -1427.2438 | 2.497 | 1.43875 / 94.66 | element 8 |
| 15 | -131.79407 | 0.999 | air |  |
| 16 | 39.73419 | 1.2 | 1.497 / 81.54 | element 9 |
| 17 | 26.8493 | 4.516 | air |  |
| 18 | -196.20856 | 1.2 | 1.87806 / 40.19 | element 10 |
| 19 | 352.89386 | 2.218 | air |  |
| 20 | -92.38609 | 1.21 | 1.59522 / 67.73 | element 11 |
| 21 | 50.29236 | 2.353 | 1.84666 / 23.78 | element 12 |
| 22 | 149.22371 | 12.294 | air |  |
| 23 | -34.08533 | 1.2 | 1.90043 / 37.37 | element 13 |
| 24 | 46.13305 | 4.585 | 1.80518 / 25.43 | element 14 |
| 25 | -70.88486 | 25.445 | air |  |
| 26 | infinity | 1.549 | air | stop |
| 27 | 103.40481 | 3.961 | 1.56883 / 56.04 | element 15 |
| 28 | -89.72209 | 0.199 | air |  |
| 29 | 35.68995 | 8.319 | 1.497 / 81.54 | element 16 |
| 30 | -36.8282 | 1.5 | 1.80518 / 25.42 | element 17 |
| 31 | 193.13725 | 7.207 | air |  |
| 32 | 51.676 | 4.775 | 1.84667 / 23.79 | element 18 |
| 33 | -92.84363 | 0.12 | air |  |
| 34 | 23.86974 | 6.597 | 1.60311 / 60.64 | element 19 |
| 35 | -101.99595 | 2 | 1.95375 / 32.32 | element 20 |
| 36 | 19.23507 | 11.494 | air |  |
| 37 | 92.37197 | 3.19 | 1.62004 / 36.26 | element 21 |
| 38 | -52.37542 | 1.22 | air |  |
| 39 | -26.87168 | 1.2 | 1.788 / 47.37 | element 22 |
| 40 | -101.5155 | 5 | air |  |
| 41 | infinity | 2 | 1.51633 / 64.14 |  |
| 42 | infinity | 27.075 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.794 | mm | 0.203 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
