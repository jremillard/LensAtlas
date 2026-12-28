# Camera lens, 20 elements, 18.773 mm, f/2.66

- lens: US10168513B2/example-3
- source: US10168513B2
- example: Example 3, TABLE-US-00007 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.773
- f_number: 2.66
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 20
elements with spherical surfaces only. The focal length is 18.773 mm at f/2.66, with a half field of
39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.69514 | 2.299 | 2.001 / 29.13 | element 1 |
| 2 | 33.73916 | 13.59 | air |  |
| 3 | -141.10134 | 2.2 | 1.89992 / 37.47 | element 2 |
| 4 | 110.49207 | 4.49 | air |  |
| 5 | 62.57255 | 3.835 | 1.75211 / 25.05 | element 3 |
| 6 | 91.17471 | 14.892 | air |  |
| 7 | -322.87061 | 3.659 | 1.59282 / 68.62 | element 4 |
| 8 | -107.64311 | 7.588 | air |  |
| 9 | 122.22826 | 2.199 | 1.77699 / 28.92 | element 5 |
| 10 | 57.09231 | 13.32 | 1.51194 / 79.04 | element 6 |
| 11 | -66.87108 | 0.12 | air |  |
| 12 | 61.62506 | 3.588 | 1.883 / 40.76 | element 7 |
| 13 | 121.2014 | 1.188 | air |  |
| 14 | 52.54675 | 3.912 | 1.59051 / 68.94 | element 8 |
| 15 | 384.98538 | 0.771 | air |  |
| 16 | 90.86711 | 1.199 | 1.9 / 31.91 | element 9 |
| 17 | 22.1534 | 6.471 | air |  |
| 18 | -42.84531 | 1.199 | 1.59282 / 68.62 | element 10 |
| 19 | 60.83884 | 0.12 | air |  |
| 20 | 41.21202 | 4.012 | 1.9 / 26.5 | element 11 |
| 21 | -64.98293 | 0.617 | air |  |
| 22 | -34.902 | 2 | 1.72776 / 51.66 | element 12 |
| 23 | -830.66341 | 36.574 | air |  |
| 24 | 88.95522 | 1.051 | 1.9 / 38 | element 13 |
| 25 | 28.17694 | 6.05 | 1.43875 / 94.66 | element 14 |
| 26 | -183.82577 | 0.15 | air |  |
| 27 | 43.19999 | 3.088 | 1.9 / 32.61 | element 15 |
| 28 | 158.51445 | 16.192 | air |  |
| 29 | infinity | 2 | air | stop |
| 30 | 53.80944 | 2.757 | 1.9 / 38 | element 16 |
| 31 | 397.21405 | 10.352 | air |  |
| 32 | 78.35478 | 1.1 | 1.79467 / 28.91 | element 17 |
| 33 | 23.10345 | 7.029 | 1.497 / 81.54 | element 18 |
| 34 | -50.73233 | 7.219 | air |  |
| 35 | 47.19526 | 10.01 | 1.497 / 81.54 | element 19 |
| 36 | -20.79019 | 3 | 1.99799 / 29.34 | element 20 |
| 37 | 104.36447 | 0 | air |  |
| 38 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 39 | infinity | 22.012 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.773 | mm | 0.0751 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
