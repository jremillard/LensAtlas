# Camera lens, 10 elements, 66.37 mm, f/2.87

- lens: US9952405B2/example-5
- source: US9952405B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 66.37
- f_number: 2.87
- half_field_deg: 23.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements with spherical surfaces only. The focal length is 66.37 mm at f/2.87, with a half field
of 23.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.9275 | 4.55 | 1.83481 / 42.72 | element 1 |
| 2 | 67.282 | 0.21 | air |  |
| 3 | 23.2448 | 4.66 | 1.51633 / 64.14 | element 2 |
| 4 | 122.346 | 0.0385 | air |  |
| 5 | 109.3991 | 0.84 | 1.64109 / 34.21 | element 3 |
| 6 | 15.9165 | 8.82 | air |  |
| 7 | infinity | 9.7 | air | stop |
| 8 | -18.6461 | 2.94 | 1.64279 / 64.42 | element 4 |
| 9 | -12.7467 | 1.27 | 1.5927 / 35.31 | element 5 |
| 10 | -66.6677 | 0.21 | air |  |
| 11 | -54.4539 | 3.36 | 1.92119 / 23.96 | element 6 |
| 12 | -35.1373 | 0.42 | air |  |
| 13 | -201.7645 | 4.04 | 1.7432 / 49.34 | element 7 |
| 14 | -39.9237 | 1.69 | air |  |
| 15 | 275.284 | 3.79 | 1.71322 / 61.14 | element 8 |
| 16 | -93.3333 | 2.54 | 1.64007 / 34.28 | element 9 |
| 17 | 119.9969 | 3.36 | air |  |
| 18 | 209.9983 | 2.95 | 1.85001 / 43 | element 10 |
| 19 | -364.216 | 33 | air |  |
| 20 | infinity | 3 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.817 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 66.37 | mm | 0.265 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 35.79 | mm | 0.143 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
