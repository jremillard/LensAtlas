# Camera lens, 12 elements, 35.377 mm, f/1.8

- lens: US9851530B2/example-5
- source: US9851530B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.377
- f_number: 1.8
- half_field_deg: 13.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements with spherical surfaces only. The focal length is 35.377 mm at f/1.8, with a half field
of 13.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 249.62824 | 2.785 | 1.72916 / 54.68 | element 1 |
| 2 | -100.1462 | 0.1 | air |  |
| 3 | 25.2017 | 1.292 | 1.80518 / 25.42 | element 2 |
| 4 | 16.99554 | 1.966 | air |  |
| 5 | 18.06882 | 4.829 | 1.89286 / 20.36 | element 3 |
| 6 | 21.7783 | 4.602 | air |  |
| 7 | infinity | 2.798 | air | stop |
| 8 | -45.26465 | 1 | 1.84666 / 23.78 | element 4 |
| 9 | 44.98842 | 3.914 | air |  |
| 10 | -13.58404 | 3.441 | 1.84666 / 23.78 | element 5 |
| 11 | 577.09873 | 5.179 | 1.755 / 52.32 | element 6 |
| 12 | -20.54517 | 0.1 | air |  |
| 13 | 1468.47875 | 3.773 | 2.00272 / 19.32 | element 7 |
| 14 | -39.51329 | 12.762 | air |  |
| 15 | 33.48091 | 6.492 | 1.497 / 81.61 | element 8 |
| 16 | -51.4725 | 1.32 | 1.9165 / 31.6 | element 9 |
| 17 | -139.5426 | 16.204 | air |  |
| 18 | 38.55227 | 4.214 | 1.9165 / 31.6 | element 10 |
| 19 | 17.62355 | 4.276 | 1.497 / 81.54 | element 11 |
| 20 | -6211.85194 | 2 | air |  |
| 21 | 43.47944 | 3 | 1.51633 / 64.14 | element 12 |
| 22 | 180.00952 | 2 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | 16.96 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.377 | mm | 0.142 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
