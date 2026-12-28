# Camera lens, 22 elements, 50.732 mm, f/2.75

- lens: US10274698B2/example-4
- source: US10274698B2
- example: Example 4, TABLE-US-00010 in text.md
- type: camera lens
- elements: 22
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.732
- f_number: 2.75
- half_field_deg: 16.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 22
elements with spherical surfaces only. The focal length is 50.732 mm at f/2.75, with a half field of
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
| 1 | -351.60418 | 2.3 | 1.48749 / 70.24 | element 1 |
| 2 | 87.03799 | 0.12 | air |  |
| 3 | 67.61306 | 3.582 | 1.85896 / 22.73 | element 2 |
| 4 | 119.92087 | 3.925 | air |  |
| 5 | -676.63823 | 2.3 | 1.91082 / 35.25 | element 3 |
| 6 | 128.88468 | 1.82 | air |  |
| 7 | 208.42536 | 6.366 | 1.43875 / 94.66 | element 4 |
| 8 | -96.09062 | 10.616 | air |  |
| 9 | 95.1777 | 2.2 | 1.80518 / 25.42 | element 5 |
| 10 | 51.01858 | 9.136 | 1.43875 / 94.66 | element 6 |
| 11 | -409.46788 | 0.12 | air |  |
| 12 | 56.5194 | 5.507 | 1.7725 / 49.6 | element 7 |
| 13 | 189.31203 | 7.955 | air |  |
| 14 | 409.55538 | 2.424 | 1.43875 / 94.66 | element 8 |
| 15 | -229.77588 | 1.001 | air |  |
| 16 | 37.50405 | 1.2 | 1.497 / 81.54 | element 9 |
| 17 | 26.09863 | 4.698 | air |  |
| 18 | -179.58155 | 1.2 | 1.84763 / 43.24 | element 10 |
| 19 | 222.6932 | 2.449 | air |  |
| 20 | -72.50144 | 1.21 | 1.59522 / 67.73 | element 11 |
| 21 | 56.79431 | 2.194 | 1.84666 / 23.78 | element 12 |
| 22 | 159.83989 | 11.594 | air |  |
| 23 | -36.19722 | 1.2 | 1.90043 / 37.37 | element 13 |
| 24 | 47.96737 | 4.749 | 1.80518 / 25.43 | element 14 |
| 25 | -64.37202 | 25.324 | air |  |
| 26 | infinity | 1.55 | air | stop |
| 27 | 102.59444 | 3.913 | 1.56883 / 56.04 | element 15 |
| 28 | -93.22223 | 0.2 | air |  |
| 29 | 36.43889 | 8.532 | 1.497 / 81.54 | element 16 |
| 30 | -36.5706 | 1.5 | 1.80518 / 25.42 | element 17 |
| 31 | 280.95233 | 7.05 | air |  |
| 32 | 53.20417 | 4.981 | 1.84667 / 23.79 | element 18 |
| 33 | -89.76146 | 0.12 | air |  |
| 34 | 24.27137 | 6.406 | 1.60311 / 60.64 | element 19 |
| 35 | -84.42265 | 2 | 1.95375 / 32.32 | element 20 |
| 36 | 19.55041 | 11.494 | air |  |
| 37 | 179.55567 | 2.586 | 1.62004 / 36.26 | element 21 |
| 38 | -68.02772 | 1.769 | air |  |
| 39 | -26.81778 | 1.201 | 1.788 / 47.37 | element 22 |
| 40 | -56.73936 | 5 | air |  |
| 41 | infinity | 2 | 1.51633 / 64.14 |  |
| 42 | infinity | 27.093 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.732 | mm | 0.203 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
