# Camera lens, 20 elements, 51.754 mm, f/2.75

- lens: US10274698B2/example-5
- source: US10274698B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.754
- f_number: 2.75
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 20
elements with spherical surfaces only. The focal length is 51.754 mm at f/2.75, with a half field of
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
| 1 | 101.58186 | 2.3 | 1.48749 / 70.24 | element 1 |
| 2 | 46.93448 | 1.345 | air |  |
| 3 | 46.6581 | 3.841 | 1.80809 / 22.76 | element 2 |
| 4 | 63.76593 | 8.588 | air |  |
| 5 | -178.82703 | 2.3 | 1.91082 / 35.25 | element 3 |
| 6 | 262.87038 | 1.206 | air |  |
| 7 | 194.77054 | 7.181 | 1.43875 / 94.66 | element 4 |
| 8 | -101.68079 | 12.585 | air |  |
| 9 | 78.64071 | 2.2 | 1.80518 / 25.42 | element 5 |
| 10 | 46.58638 | 10.307 | 1.43875 / 94.66 | element 6 |
| 11 | -463.38032 | 0.119 | air |  |
| 12 | 52.71886 | 5.964 | 1.74808 / 52.94 | element 7 |
| 13 | 152.88037 | 8.251 | air |  |
| 14 | 290.54416 | 2.665 | 1.43875 / 94.66 | element 8 |
| 15 | -262.55976 | 1.001 | air |  |
| 16 | 84.83984 | 1.2 | 1.59522 / 67.73 | element 9 |
| 17 | 22.01212 | 5.838 | air |  |
| 18 | -60.55231 | 1.2 | 1.741 / 52.64 | element 10 |
| 19 | 62.66885 | 0.59 | air |  |
| 20 | 43.70235 | 3.744 | 1.80518 / 25.42 | element 11 |
| 21 | -293.40033 | 8.894 | air |  |
| 22 | -27.18456 | 1.2 | 1.497 / 81.54 | element 12 |
| 23 | -211.67295 | 24.676 | air |  |
| 24 | infinity | 1.55 | air | stop |
| 25 | 112.95222 | 3.599 | 1.71855 / 55.3 | element 13 |
| 26 | -95.58218 | 0.199 | air |  |
| 27 | 37.10173 | 7.907 | 1.497 / 81.54 | element 14 |
| 28 | -36.93928 | 1.3 | 1.93407 / 24.09 | element 15 |
| 29 | 520.96761 | 7.003 | air |  |
| 30 | 60.11914 | 4.675 | 1.84667 / 23.79 | element 16 |
| 31 | -79.27606 | 0.12 | air |  |
| 32 | 27.14052 | 6.387 | 1.59282 / 68.62 | element 17 |
| 33 | -95.02558 | 1.4 | 1.90627 / 37.37 | element 18 |
| 34 | 21.58292 | 11.494 | air |  |
| 35 | 85.66741 | 3.698 | 1.54993 / 45.64 | element 19 |
| 36 | -52.45877 | 3.219 | air |  |
| 37 | -25.55472 | 1.2 | 1.82646 / 45.35 | element 20 |
| 38 | -58.29488 | 5 | air |  |
| 39 | infinity | 2 | 1.51633 / 64.14 |  |
| 40 | infinity | 26.603 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.754 | mm | 0.207 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
