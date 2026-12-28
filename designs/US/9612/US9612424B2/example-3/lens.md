# Camera lens, 15 elements, 1 mm, f/1.9

- lens: US9612424B2/example-3
- source: US9612424B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 33.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
15 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
33.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.85584 | 0.3174 | 1.6968 / 55.53 | element 1 |
| 2 | 57.348013 | 0.008 | air |  |
| 3 | 3.670022 | 0.088 | 1.618 / 63.33 | element 2 |
| 4 | 0.933027 | 0.3779 | air |  |
| 5 | 1.629257 | 0.064 | 1.618 / 63.33 | element 3 |
| 6 | 0.960176 | 0.2858 | air |  |
| 7 | -1.223011 | 0.068 | 1.72047 / 34.71 | element 4 |
| 8 | 1.887217 | 0.1658 | air |  |
| 9 | 14.813114 | 0.2105 | 1.883 / 40.76 | element 5 |
| 10 | -1.704882 | 0.0078 | air |  |
| 11 | 3.755185 | 0.3398 | 1.84661 / 23.78 | element 6 |
| 12 | 38.186375 | 0.5177 | air |  |
| 13 | 4.194478 | 0.206 | 1.497 / 81.54 | element 7 |
| 14 | -2.014008 | 0.011 | air |  |
| 15 | 17.196508 | 0.06 | 1.51823 / 58.9 | element 8 |
| 16 | 2.203429 | 0.1079 | air |  |
| 17 | infinity | 0.2608 | air | stop |
| 18 | 3.488653 | 0.1253 | 1.84661 / 23.78 | element 9 |
| 19 | 17.896435 | 0.1443 | air |  |
| 20 | 1.152695 | 0.056 | 1.84661 / 23.78 | element 10 |
| 21 | 0.730268 | 0.3205 | 1.603 / 65.44 | element 11 |
| 22 | -2.260322 | 0.0139 | air |  |
| 23 | -5.05084 | 0.048 | 1.59551 / 39.24 | element 12 |
| 24 | 0.91088 | 0.1459 | air |  |
| 25 | -8.364598 | 0.3002 | 1.497 / 81.54 | element 13 |
| 26 | -0.654389 | 0.0719 | 1.883 / 40.76 | element 14 |
| 27 | -2.041989 | 0.008 | air |  |
| 28 | 4.232574 | 0.2617 | 1.883 / 40.76 | element 15 |
| 29 | -1.809584 | 0.1999 | air |  |
| 30 | infinity | 0.0919 | 1.51633 / 64.14 |  |
| 31 | infinity | 1.1196 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
