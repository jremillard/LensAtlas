# Camera lens, 10 elements, 64.88 mm, f/2.87

- lens: US9952405B2/example-4
- source: US9952405B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 64.88
- f_number: 2.87
- half_field_deg: 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements with spherical surfaces only. The focal length is 64.88 mm at f/2.87, with a half field
of 24.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.9528 | 4.4286 | 1.83481 / 42.72 | element 1 |
| 2 | 67.2241 | 0.2 | air |  |
| 3 | 23.6128 | 4.5011 | 1.51633 / 64.14 | element 2 |
| 4 | 127.1184 | 0.01 | air |  |
| 5 | 112.8541 | 1.014 | 1.6398 / 34.47 | element 3 |
| 6 | 16.057 | 8.8196 | air |  |
| 7 | infinity | 8.837 | air | stop |
| 8 | -18.8301 | 2.94 | 1.59282 / 68.62 | element 4 |
| 9 | -13.3804 | 1.2701 | 1.5927 / 35.31 | element 5 |
| 10 | -66.6656 | 0.3191 | air |  |
| 11 | -52.5261 | 3.7804 | 2.001 / 29.13 | element 6 |
| 12 | -33.7983 | 0.4204 | air |  |
| 13 | -320.6735 | 4.2 | 1.7432 / 49.34 | element 7 |
| 14 | -39.2668 | 1.26 | air |  |
| 15 | -2705.5138 | 3.3597 | 1.62334 / 65.17 | element 8 |
| 16 | -93.3343 | 4.2004 | air |  |
| 17 | -74 | 2.3096 | 1.67702 / 31.64 | element 9 |
| 18 | 288.4012 | 0.8396 | air |  |
| 19 | 3614.1596 | 3.3604 | 1.883 / 40.8 | element 10 |
| 20 | -131.8879 | 30 | air |  |
| 21 | infinity | 3 | 1.5168 / 64.2 |  |
| 22 | infinity | 1.9578 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 64.88 | mm | 0.26 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 33.94 | mm | 0.136 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
