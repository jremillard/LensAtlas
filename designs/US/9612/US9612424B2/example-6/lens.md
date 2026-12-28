# Camera lens, 16 elements, 1 mm, f/1.9

- lens: US9612424B2/example-6
- source: US9612424B2
- example: Example 6, TABLE-US-00011 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
16 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
34.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.811503 | 0.1926 | 1.7859 / 44.2 | element 1 |
| 2 | -44.122145 | 0.008 | air |  |
| 3 | 2.521631 | 0.0982 | 1.497 / 81.54 | element 2 |
| 4 | 0.887334 | 0.4852 | air |  |
| 5 | 2.482931 | 0.0622 | 1.6968 / 55.53 | element 3 |
| 6 | 1.116216 | 0.359 | air |  |
| 7 | -1.017341 | 0.0529 | 1.80809 / 22.76 | element 4 |
| 8 | 3.498217 | 0.1706 | 1.43875 / 94.93 | element 5 |
| 9 | -5.641608 | 0.0885 | air |  |
| 10 | -8.819018 | 0.2327 | 1.834 / 37.16 | element 6 |
| 11 | -1.418622 | 0.0076 | air |  |
| 12 | 3.395143 | 0.2018 | 1.84139 / 24.56 | element 7 |
| 13 | -4.731431 | 0.6353 | air |  |
| 14 | 1.37101 | 0.2881 | 1.6968 / 55.53 | element 8 |
| 15 | -1.943081 | 0.0481 | 1.53172 / 48.84 | element 9 |
| 16 | 0.997555 | 0.2113 | air |  |
| 17 | infinity | 0.268 | air | stop |
| 18 | 6.45911 | 0.0561 | 1.83481 / 42.73 | element 10 |
| 19 | 0.952846 | 0.2645 | 1.497 / 81.54 | element 11 |
| 20 | -1.261655 | 0.0622 | air |  |
| 21 | -0.760596 | 0.0481 | 1.56732 / 42.82 | element 12 |
| 22 | -9.799699 | 0.008 | air |  |
| 23 | 4.651409 | 0.3972 | 1.43875 / 94.93 | element 13 |
| 24 | -0.691673 | 0.0513 | 1.84666 / 23.78 | element 14 |
| 25 | -0.867648 | 0.008 | air |  |
| 26 | 7.996745 | 0.1742 | 1.71299 / 53.87 | element 15 |
| 27 | -3.649802 | 0.008 | air |  |
| 28 | 11.552676 | 0.1218 | 1.834 / 37.16 | element 16 |
| 29 | -11.552676 | 0.2005 | air |  |
| 30 | infinity | 0.0922 | 1.51633 / 64.14 |  |
| 31 | infinity | 1.12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
