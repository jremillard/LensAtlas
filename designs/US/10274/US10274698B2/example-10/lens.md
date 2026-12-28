# Camera lens, 20 elements, 51.717 mm, f/2.75

- lens: US10274698B2/example-10
- source: US10274698B2
- example: Example 10, TABLE-US-00028 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.717
- f_number: 2.75
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 20
elements with spherical surfaces only. The focal length is 51.717 mm at f/2.75, with a half field of
15.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 84.33302 | 2.3 | 1.497 / 81.54 | element 1 |
| 2 | 46.47702 | 1.245 | air |  |
| 3 | 45.5022 | 2.939 | 1.92286 / 20.88 | element 2 |
| 4 | 56.56331 | 9.512 | air |  |
| 5 | -169.7109 | 2.3 | 1.90265 / 35.72 | element 3 |
| 6 | 267.6183 | 1.09 | air |  |
| 7 | 176.97175 | 7.055 | 1.43875 / 94.66 | element 4 |
| 8 | -108.07583 | 12.813 | air |  |
| 9 | 81.86593 | 2.2 | 1.80518 / 25.42 | element 5 |
| 10 | 46.46573 | 10.018 | 1.43875 / 94.66 | element 6 |
| 11 | -495.059 | 0.119 | air |  |
| 12 | 54.03392 | 5.821 | 1.74808 / 52.94 | element 7 |
| 13 | 182.13623 | 8.565 | air |  |
| 14 | 219.25407 | 2.67 | 1.43875 / 94.66 | element 8 |
| 15 | -269.90546 | 1 | air |  |
| 16 | 86.81531 | 1.2 | 1.59536 / 65.33 | element 9 |
| 17 | 22.16664 | 5.913 | air |  |
| 18 | -58.24121 | 1.2 | 1.74431 / 53.57 | element 10 |
| 19 | 63.12221 | 0.708 | air |  |
| 20 | 44.76345 | 3.702 | 1.80518 / 25.42 | element 11 |
| 21 | -245.08708 | 8.92 | air |  |
| 22 | -27.41677 | 1.2 | 1.497 / 81.54 | element 12 |
| 23 | -228.52236 | 24.682 | air |  |
| 24 | infinity | 1.549 | air | stop |
| 25 | 113.98776 | 3.527 | 1.71855 / 55.3 | element 13 |
| 26 | -92.98804 | 0.199 | air |  |
| 27 | 36.95164 | 7.753 | 1.497 / 81.54 | element 14 |
| 28 | -36.99799 | 1.3 | 1.93407 / 24.09 | element 15 |
| 29 | 500.91063 | 7.477 | air |  |
| 30 | 59.75851 | 4.61 | 1.84667 / 23.79 | element 16 |
| 31 | -79.40423 | 0.12 | air |  |
| 32 | 27.4918 | 6.385 | 1.59282 / 68.62 | element 17 |
| 33 | -90.28915 | 1.4 | 1.90627 / 37.37 | element 18 |
| 34 | 21.75573 | 11.494 | air |  |
| 35 | 85.84535 | 3.702 | 1.54993 / 45.64 | element 19 |
| 36 | -50.12489 | 3.179 | air |  |
| 37 | -25.65613 | 1.2 | 1.82646 / 45.35 | element 20 |
| 38 | -61.80456 | 5 | air |  |
| 39 | infinity | 2 | 1.51633 / 64.14 |  |
| 40 | infinity | 26.455 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.717 | mm | 0.207 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
