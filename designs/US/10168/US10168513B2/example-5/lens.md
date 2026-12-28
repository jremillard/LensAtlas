# Camera lens, 20 elements, 18.485 mm, f/2.66

- lens: US10168513B2/example-5
- source: US10168513B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.485
- f_number: 2.66
- half_field_deg: 39.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 20
elements with spherical surfaces only. The focal length is 18.485 mm at f/2.66, with a half field of
39.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.01482 | 2.3 | 2.001 / 29.13 | element 1 |
| 2 | 34.25815 | 13.114 | air |  |
| 3 | -152.86228 | 2.199 | 1.90043 / 37.37 | element 2 |
| 4 | 102.27104 | 4.189 | air |  |
| 5 | 61.27633 | 3.754 | 1.75089 / 25.13 | element 3 |
| 6 | 86.86483 | 15.742 | air |  |
| 7 | -392.22913 | 3.708 | 1.59282 / 68.62 | element 4 |
| 8 | -111.87408 | 6.82 | air |  |
| 9 | 118.61091 | 2.2 | 1.76223 / 27.92 | element 5 |
| 10 | 56.30436 | 13.319 | 1.51111 / 79.17 | element 6 |
| 11 | -68.33072 | 0.121 | air |  |
| 12 | 61.84838 | 3.476 | 1.883 / 40.76 | element 7 |
| 13 | 118.22863 | 1.125 | air |  |
| 14 | 52.84953 | 4.029 | 1.59282 / 68.62 | element 8 |
| 15 | 293.38233 | 0.668 | air |  |
| 16 | 81.06942 | 1.201 | 1.9 / 31.88 | element 9 |
| 17 | 22.16046 | 6.204 | air |  |
| 18 | -41.6334 | 1.2 | 1.59282 / 68.62 | element 10 |
| 19 | 58.23181 | 0.121 | air |  |
| 20 | 40.04869 | 4.256 | 1.9 / 25.03 | element 11 |
| 21 | -57.89196 | 1.701 | air |  |
| 22 | -34.29561 | 2 | 1.79228 / 42.51 | element 12 |
| 23 | 447.37689 | 31.038 | air |  |
| 24 | 80.85851 | 1.051 | 1.9 / 38 | element 13 |
| 25 | 28.27674 | 6.063 | 1.43875 / 94.66 | element 14 |
| 26 | -139.22704 | 0.151 | air |  |
| 27 | 42.31198 | 3.176 | 1.9 / 34.85 | element 15 |
| 28 | 159.876 | 17.177 | air |  |
| 29 | infinity | 2 | air | stop |
| 30 | 58.12158 | 2.56 | 1.89999 / 38 | element 16 |
| 31 | 431.24761 | 10.496 | air |  |
| 32 | 73.64056 | 1.101 | 1.77901 / 28.87 | element 17 |
| 33 | 23.30934 | 6.919 | 1.497 / 81.54 | element 18 |
| 34 | -52.50435 | 6.349 | air |  |
| 35 | 44.65602 | 10.01 | 1.497 / 81.54 | element 19 |
| 36 | -20.75262 | 3 | 1.99162 / 29.77 | element 20 |
| 37 | 106.07495 | 23.521 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.485 | mm | 0.0739 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
