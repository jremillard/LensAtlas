# Camera lens, 15 elements, 1 mm, f/1.9

- lens: US9470873B2/example-7
- source: US9470873B2
- example: Example 7, TABLE-US-00013 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 29.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
15 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
29.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.35715 | 0.1652 | 1.83481 / 42.73 | element 1 |
| 2 | -69.59278 | 0.0069 | air |  |
| 3 | 1.5669 | 0.076 | 1.497 / 81.54 | element 2 |
| 4 | 0.68277 | 0.3392 | air |  |
| 5 | -2.12015 | 0.0518 | 1.80518 / 25.42 | element 3 |
| 6 | 1.21477 | 0.3348 | air |  |
| 7 | -2.733 | 0.2152 | 1.83481 / 42.73 | element 4 |
| 8 | -1.47603 | 0.1337 | air |  |
| 9 | 1.40467 | 0.1657 | 1.90366 / 31.32 | element 5 |
| 10 | 112.23599 | 0.2036 | air |  |
| 11 | -10.80209 | 0.0518 | 1.57501 / 41.5 | element 6 |
| 12 | 1.82603 | 0.1427 | air |  |
| 13 | -1.30234 | 0.0518 | 1.84661 / 23.78 | element 7 |
| 14 | -3.59743 | 0.1039 | 1.497 / 81.54 | element 8 |
| 15 | -1.71585 | 0.0084 | air |  |
| 16 | -9.92938 | 0.1225 | 1.84661 / 23.78 | element 9 |
| 17 | -1.66531 | 0.0794 | air |  |
| 18 | infinity | 0.2157 | air | stop |
| 19 | 3.2289 | 0.0833 | 1.804 / 46.57 | element 10 |
| 20 | -14.83331 | 0.2418 | air |  |
| 21 | 10.80062 | 0.0414 | 1.62588 / 35.7 | element 11 |
| 22 | 1.15746 | 0.0513 | air |  |
| 23 | 2.80595 | 0.3177 | 1.497 / 81.54 | element 12 |
| 24 | -0.64819 | 0.1015 | 1.84661 / 23.78 | element 13 |
| 25 | -1.39929 | 0.0069 | air |  |
| 26 | -12.93548 | 0.086 | 1.57099 / 50.8 | element 14 |
| 27 | -3.3102 | 0.3824 | air |  |
| 28 | infinity | 0.1674 | 1.58913 / 61.14 | element 15 |
| 29 | -1.46883 | 0.8926 | air |  |
| 30 | infinity | 0.0794 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.2612 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
