# Camera lens, 14 elements, 1 mm, f/1.9

- lens: US9405106B2/example-1
- source: US9405106B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 23.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
23.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.78494 | 0.21135 | 1.72916 / 54.68 | element 1 |
| 2 | 9.115908 | 0.00238 | air |  |
| 3 | 1.13297 | 0.23805 | 1.8061 / 33.27 | element 2 |
| 4 | 0.604269 | 0.15954 | air |  |
| 5 | 1.681453 | 0.0476 | 1.48749 / 70.23 | element 3 |
| 6 | 0.496523 | 0.11903 | air |  |
| 7 | 0.647244 | 0.21424 | 1.76182 / 26.52 | element 4 |
| 8 | 1.004037 | 0.04835 | air |  |
| 9 | 5.365038 | 0.0476 | 1.48749 / 70.23 | element 5 |
| 10 | 0.581188 | 0.13951 | air |  |
| 11 | -0.552693 | 0.14307 | 1.497 / 81.54 | element 6 |
| 12 | -0.371302 | 0.14283 | 1.834 / 37.16 | element 7 |
| 13 | -0.595704 | 0.00238 | air |  |
| 14 | 1.118642 | 0.33351 | 1.497 / 81.54 | element 8 |
| 15 | -0.532675 | 0.08451 | 1.51823 / 58.9 | element 9 |
| 16 | -1.046698 | 0.13657 | air |  |
| 17 | infinity | 0.41156 | air | stop |
| 18 | -12.37235 | 0.15933 | 1.497 / 81.54 | element 10 |
| 19 | -0.560183 | 0.0357 | 1.79952 / 42.22 | element 11 |
| 20 | -1.118128 | 0.32351 | air |  |
| 21 | 1.388605 | 0.10107 | 1.497 / 81.54 | element 12 |
| 22 | 11.860127 | 0.06097 | air |  |
| 23 | 2.218952 | 0.04761 | 1.804 / 46.58 | element 13 |
| 24 | 0.898894 | 0.26511 | air |  |
| 25 | 1.058433 | 0.194 | 1.72916 / 54.68 | element 14 |
| 26 | -12.91019 | 0.23805 | air |  |
| 27 | infinity | 0.05475 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.40157 | air | to the image |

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
