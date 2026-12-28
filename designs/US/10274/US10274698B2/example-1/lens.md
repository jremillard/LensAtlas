# Camera lens, 22 elements, 51.501 mm, f/2.75

- lens: US10274698B2/example-1
- source: US10274698B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.501
- f_number: 2.75
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 22
elements with spherical surfaces only. The focal length is 51.501 mm at f/2.75, with a half field of
16.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 227.53208 | 2 | 1.48749 / 70.24 | element 1 |
| 2 | 58.06068 | 1.1 | air |  |
| 3 | 54.24869 | 4.999 | 1.84667 / 23.79 | element 2 |
| 4 | 89.11491 | 8.536 | air |  |
| 5 | -183.2674 | 2 | 1.8515 / 40.78 | element 3 |
| 6 | 145.81689 | 2.172 | air |  |
| 7 | 167.9109 | 6.768 | 1.497 / 81.54 | element 4 |
| 8 | -99.07974 | 10.172 | air |  |
| 9 | 73.95686 | 2.2 | 1.84667 / 23.79 | element 5 |
| 10 | 46.20207 | 9.433 | 1.43875 / 94.66 | element 6 |
| 11 | infinity | 0.2 | air |  |
| 12 | 63.89396 | 6.087 | 1.72916 / 54.68 | element 7 |
| 13 | 399.48871 | 14.039 | air |  |
| 14 | -334.18732 | 1.201 | 1.90043 / 37.37 | element 8 |
| 15 | 37.98668 | 4.44 | air |  |
| 16 | -34.45616 | 1.2 | 1.497 / 81.54 | element 9 |
| 17 | 59.68418 | 0.7 | air |  |
| 18 | 59.05649 | 4.82 | 1.84667 / 23.79 | element 10 |
| 19 | -59.05649 | 1.2 | 1.8515 / 40.78 | element 11 |
| 20 | 259.91618 | 22.245 | air |  |
| 21 | 383.97122 | 2.538 | 1.90366 / 31.31 | element 12 |
| 22 | -102.36294 | 0.2 | air |  |
| 23 | 214.98722 | 4.862 | 1.603 / 65.44 | element 13 |
| 24 | -36.73949 | 1.2 | 1.71736 / 29.51 | element 14 |
| 25 | -198.1162 | 13.006 | air |  |
| 26 | infinity | 2.172 | air | stop |
| 27 | 42.08259 | 5.227 | 1.56883 / 56.04 | element 15 |
| 28 | -421.05708 | 0.393 | air |  |
| 29 | 46.57231 | 7.179 | 1.43875 / 94.66 | element 16 |
| 30 | -34.00142 | 1.201 | 1.85025 / 30.05 | element 17 |
| 31 | 59.79695 | 7.569 | air |  |
| 32 | 146.12182 | 4.807 | 1.84667 / 23.79 | element 18 |
| 33 | -42.10362 | 0.4 | air |  |
| 34 | 39.90271 | 4.318 | 1.603 / 65.44 | element 19 |
| 35 | -240.42306 | 1.2 | 1.95375 / 32.32 | element 20 |
| 36 | 26.81888 | 6.525 | air |  |
| 37 | 36.79585 | 3 | 1.90366 / 31.31 | element 21 |
| 38 | 67.98562 | 4.525 | air |  |
| 39 | -24.57063 | 1.2 | 1.51633 / 64.14 | element 22 |
| 40 | -39.43088 | 5 | air |  |
| 41 | infinity | 2 | 1.51633 / 64.14 |  |
| 42 | infinity | 30.658 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.501 | mm | 0.206 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
