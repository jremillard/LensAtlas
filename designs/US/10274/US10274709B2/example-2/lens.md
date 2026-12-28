# Camera lens, 14 elements, 116.376 mm, f/4.12

- lens: US10274709B2/example-2
- source: US10274709B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 116.376
- f_number: 4.12
- half_field_deg: 13.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 116.376 mm at f/4.12, with a half
field of 13.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.42973 | 4.875 | 1.48749 / 70.24 | element 1 |
| 2 | -298.93495 | 0.15 | air |  |
| 3 | 43.41839 | 6.497 | 1.497 / 81.54 | element 2 |
| 4 | -173.72597 | 1.3 | 1.834 / 37.34 | element 3 |
| 5 | 39.06282 | 0.611 | air |  |
| 6 | 47.72468 | 4.125 | 1.83481 / 42.72 | element 4 |
| 7 | 6463.72415 | 3.083 | air |  |
| 8 | -168.71659 | 1.3 | 1.83481 / 42.72 | element 5 |
| 9 | 32.58873 | 4.238 | air |  |
| 10 | -87.82021 | 1.31 | 1.72047 / 34.71 | element 6 |
| 11 | 32.07308 | 5.5 | 2.0509 / 26.94 | element 7 |
| 12 | -162.87433 | 20.468 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | 100.10881 | 6.3 | 1.497 / 81.54 | element 8 |
| 15 | -36.89167 | 1.3 | 1.79952 / 42.22 | element 9 |
| 16 | -66.08724 | 24.493 | air |  |
| 17 | -114.07498 | 2.724 | 1.673 / 38.15 | element 10 |
| 18 | -49.80311 | 1.5 | air |  |
| 19 | 160.27256 | 4.544 | 1.497 / 81.54 | element 11 |
| 20 | -43.82194 | 1.3 | 1.69895 / 30.13 | element 12 |
| 21 | -146.95847 | 27.749 | air |  |
| 22 | -48.96668 | 1.31 | 1.816 / 46.62 | element 13 |
| 23 | 35.07179 | 6.25 | 1.834 / 37.16 | element 14 |
| 24 | -821.51397 | 35.828 | air |  |
| 25 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.024 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 116.376 | mm | 0.466 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
