# Camera lens, 19 elements, 1 mm, f/1.9

- lens: US9423596B2/example-1
- source: US9423596B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Retrofocus-type wide angle lens and imaging
apparatus". It has 19 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with
a half field of 37.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.9363 | 0.28 | 1.7725 / 49.6 | element 1 |
| 2 | 12.319 | 0.01 | air |  |
| 3 | 2.9576 | 0.11 | 1.618 / 63.33 | element 2 |
| 4 | 0.9988 | 0.45 | air |  |
| 5 | 4.8007 | 0.13 | 1.80518 / 25.42 | element 3 |
| 6 | 1.1389 | 0.43 | air |  |
| 7 | 3.9048 | 0.07 | 1.48749 / 70.23 | element 4 |
| 8 | 2.116 | 0.53 | air |  |
| 9 | 7.6245 | 0.53 | 1.90366 / 31.32 | element 5 |
| 10 | -0.9548 | 0 | 1.56002 / 37.65 | element 6 |
| 11 | -0.9548 | 0.1 | 1.84661 / 23.78 | element 7 |
| 12 | -3.5546 | 0.29 | air |  |
| 13 | -2.0163 | 0.05 | 1.60562 / 43.7 | element 8 |
| 14 | 7.6677 | 0 | 1.56002 / 37.65 | element 9 |
| 15 | 7.6677 | 0.21 | 1.80518 / 25.42 | element 10 |
| 16 | -2.1903 | 0.38 | air |  |
| 17 | infinity | 0.3 | air | stop |
| 18 | 1.1391 | 0.14 | 1.51633 / 64.14 | element 11 |
| 19 | 1.5798 | 0.13 | air |  |
| 20 | 2.5125 | 0.1 | 1.51823 / 58.9 | element 12 |
| 21 | 1.4009 | 0.32 | air |  |
| 22 | 2.3878 | 0.08 | 1.80518 / 25.42 | element 13 |
| 23 | 1.1106 | 0 | 1.56002 / 37.65 | element 14 |
| 24 | 1.1106 | 0.24 | 1.497 / 81.54 | element 15 |
| 25 | -3.9634 | 0.01 | air |  |
| 26 | 5.2415 | 0.25 | 1.497 / 81.54 | element 16 |
| 27 | -1.1023 | 0 | 1.56002 / 37.65 | element 17 |
| 28 | -1.1023 | 0.14 | 1.80518 / 25.42 | element 18 |
| 29 | -3.8992 | 0.15 | air |  |
| 30 | 47.7185 | 0.23 | 1.8 / 29.84 | element 19 |
| 31 | -3.0888 | 1.21 | air |  |
| 32 | infinity | 0.11 | 1.51633 / 64.14 |  |
| 33 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
