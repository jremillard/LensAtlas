# Telephoto lens, 18 elements, 87.42 mm, f/2.88

- lens: US10620398B2/example-7
- source: US10620398B2
- example: Example 7, TABLE-US-00013 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.42
- f_number: 2.88
- half_field_deg: 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens having a high maximum imaging
magnification and a small F number and imaging apparatus". It has 18 elements with spherical
surfaces only. The focal length is 87.42 mm at f/2.88, with a half field of 8.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -223.2691 | 1.81 | 2.001 / 29.13 | element 1 |
| 2 | 194.77789 | 7 | 1.58913 / 61.13 | element 2 |
| 3 | -85.96819 | 0.2 | air |  |
| 4 | 250.28882 | 3.366 | 1.59522 / 67.73 | element 3 |
| 5 | -180.24201 | 0.2 | air |  |
| 6 | 62.1245 | 3.592 | 1.72916 / 54.68 | element 4 |
| 7 | 276.349 | 4.634 | air |  |
| 8 | -139.23971 | 2.51 | 1.92286 / 18.9 | element 5 |
| 9 | -76.31727 | 1.35 | 1.58313 / 59.37 | element 6 |
| 10 | 50.5352 | 27.256 | air |  |
| 11 | infinity | 33.344 | air | stop |
| 12 | 40.70658 | 4.534 | 1.43875 / 94.66 | element 7 |
| 13 | -210.88503 | 0.1 | air |  |
| 14 | 47.05501 | 1.09 | 1.7495 / 35.33 | element 8 |
| 15 | 21.36234 | 4.64 | 1.497 / 81.54 | element 9 |
| 16 | -654.93715 | 2.2 | air |  |
| 17 | -29.98759 | 1.01 | 1.92286 / 18.9 | element 10 |
| 18 | -44.49849 | 3.4 | 1.6968 / 55.53 | element 11 |
| 19 | -29.92767 | 2.5 | air |  |
| 20 | 100.62261 | 1.03 | 1.717 / 47.93 | element 12 |
| 21 | 15.625 | 3.1 | 2.00069 / 25.46 | element 13 |
| 22 | 23.02461 | 3.5 | air |  |
| 23 | -233.50476 | 1.5 | 1.65844 / 50.88 | element 14 |
| 24 | 61.8441 | 4 | air |  |
| 25 | -38.53493 | 1.09 | 1.79952 / 42.22 | element 15 |
| 26 | 162.34147 | 5 | 2.001 / 29.13 | element 16 |
| 27 | -45.67021 | 0.1 | air |  |
| 28 | 54.54459 | 5 | 1.755 / 52.32 | element 17 |
| 29 | -45.02371 | 4 | air |  |
| 30 | -31.38342 | 1.15 | 1.92286 / 18.9 | element 18 |
| 31 | -53.47173 | 28.881 | air |  |
| 32 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 33 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.42 | mm | 0.35 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
