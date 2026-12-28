# Camera lens, 20 elements, 18.954 mm, f/2.66

- lens: US10168513B2/example-1
- source: US10168513B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.954
- f_number: 2.66
- half_field_deg: 38.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 20
elements with spherical surfaces only. The focal length is 18.954 mm at f/2.66, with a half field of
38.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 29.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.24179 | 2.3 | 2.001 / 29.13 | element 1 |
| 2 | 36.36367 | 12.396 | air |  |
| 3 | -159.96478 | 2.199 | 1.90043 / 37.37 | element 2 |
| 4 | 107.72364 | 10.43 | air |  |
| 5 | 68.75317 | 4.094 | 1.72084 / 27.06 | element 3 |
| 6 | 110.51072 | 9.897 | air |  |
| 7 | -510.10131 | 3.814 | 1.59135 / 68.82 | element 4 |
| 8 | -116.83894 | 7.167 | air |  |
| 9 | 116.55003 | 2.2 | 1.7769 / 26.16 | element 5 |
| 10 | 49.94545 | 13.319 | 1.52189 / 77.37 | element 6 |
| 11 | -77.88064 | 0.12 | air |  |
| 12 | 62.90982 | 3.661 | 1.87893 / 41.16 | element 7 |
| 13 | 136.05012 | 1.071 | air |  |
| 14 | 55.52215 | 4.442 | 1.59282 / 68.62 | element 8 |
| 15 | 305.49002 | 0.499 | air |  |
| 16 | 73.27567 | 1.199 | 1.9 / 35.22 | element 9 |
| 17 | 22.56967 | 5.871 | air |  |
| 18 | -41.89884 | 1.2 | 1.59282 / 68.62 | element 10 |
| 19 | 48.6268 | 0.12 | air |  |
| 20 | 34.85092 | 4.364 | 1.9 / 22.99 | element 11 |
| 21 | -72.06425 | 5.347 | air |  |
| 22 | -31.23903 | 2 | 1.89982 / 36.86 | element 12 |
| 23 | 167.99167 | 19.81 | air |  |
| 24 | 102.81542 | 1.051 | 1.9 / 35.43 | element 13 |
| 25 | 30.34761 | 6.224 | 1.48789 / 86.36 | element 14 |
| 26 | -63.72015 | 0.151 | air |  |
| 27 | 45.14367 | 3.16 | 1.89999 / 38 | element 15 |
| 28 | 260.36165 | 16.671 | air |  |
| 29 | infinity | 8.811 | air | stop |
| 30 | 65.53926 | 2.832 | 1.9 / 38 | element 16 |
| 31 | -523.43116 | 7.492 | air |  |
| 32 | 81.27867 | 1.9 | 1.78519 / 31.9 | element 17 |
| 33 | 23.99563 | 6.685 | 1.497 / 81.54 | element 18 |
| 34 | -56.11055 | 2.597 | air |  |
| 35 | 48.3045 | 10.01 | 1.497 / 81.54 | element 19 |
| 36 | -22.30546 | 3 | 1.98943 / 29.91 | element 20 |
| 37 | 125.66404 | 0 | air |  |
| 38 | infinity | 2.3 | 1.51633 / 64.14 |  |
| 39 | infinity | 24.682 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.954 | mm | 0.0758 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
