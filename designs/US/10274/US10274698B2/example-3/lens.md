# Camera lens, 22 elements, 51.488 mm, f/2.75

- lens: US10274698B2/example-3
- source: US10274698B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.488
- f_number: 2.75
- half_field_deg: 16
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 22
elements with spherical surfaces only. The focal length is 51.488 mm at f/2.75, with a half field of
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
| 1 | 127.00423 | 2 | 1.48749 / 70.24 | element 1 |
| 2 | 42.66604 | 1.598 | air |  |
| 3 | 43.69414 | 5 | 1.85896 / 22.73 | element 2 |
| 4 | 60.69499 | 8.663 | air |  |
| 5 | -140.21011 | 2 | 1.801 / 34.97 | element 3 |
| 6 | 256.9909 | 1.081 | air |  |
| 7 | 187.17279 | 6.87 | 1.497 / 81.54 | element 4 |
| 8 | -91.67863 | 9.929 | air |  |
| 9 | 56.56356 | 2 | 1.84667 / 23.79 | element 5 |
| 10 | 40.25739 | 10.649 | 1.43875 / 94.66 | element 6 |
| 11 | 14734.22239 | 0.12 | air |  |
| 12 | 62.01141 | 5.105 | 1.603 / 65.44 | element 7 |
| 13 | 191.54358 | 1.094 | air |  |
| 14 | 40.26894 | 3.886 | 1.48749 / 70.24 | element 8 |
| 15 | 20.70202 | 7.214 | air |  |
| 16 | -173.50486 | 1.21 | 1.497 / 81.54 | element 9 |
| 17 | 22.41667 | 4.377 | 1.85025 / 30.05 | element 10 |
| 18 | 51.00575 | 3.859 | air |  |
| 19 | -41.1725 | 1.2 | 1.755 / 52.32 | element 11 |
| 20 | -785.22816 | 28.57 | air |  |
| 21 | 256.65707 | 2.525 | 1.834 / 37.16 | element 12 |
| 22 | -109.07337 | 0.2 | air |  |
| 23 | -168.05819 | 4.581 | 1.48749 / 70.24 | element 13 |
| 24 | -28.32645 | 1.41 | 1.5927 / 35.31 | element 14 |
| 25 | -72.20608 | 10.937 | air |  |
| 26 | infinity | 1.017 | air | stop |
| 27 | 59.43515 | 3.508 | 1.56883 / 56.04 | element 15 |
| 28 | -317.75521 | 0.12 | air |  |
| 29 | 35.0589 | 7.299 | 1.43875 / 94.66 | element 16 |
| 30 | -37.96163 | 1.2 | 1.85025 / 30.05 | element 17 |
| 31 | 55.43706 | 7.623 | air |  |
| 32 | 119.41579 | 4.297 | 1.84667 / 23.79 | element 18 |
| 33 | -45.52911 | 1.752 | air |  |
| 34 | 32.8612 | 4.683 | 1.6223 / 53.17 | element 19 |
| 35 | -116.67145 | 1.2 | 1.95375 / 32.32 | element 20 |
| 36 | 26.07586 | 18.796 | air |  |
| 37 | -25.76438 | 1.2 | 1.48749 / 70.24 | element 21 |
| 38 | -46.44353 | 0.563 | air |  |
| 39 | 55.84867 | 2.706 | 1.95375 / 32.32 | element 22 |
| 40 | 205.1259 | 5 | air |  |
| 41 | infinity | 2 | 1.51633 / 64.14 |  |
| 42 | infinity | 24.408 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.488 | mm | 0.206 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
