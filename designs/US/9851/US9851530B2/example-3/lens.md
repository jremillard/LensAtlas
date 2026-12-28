# Camera lens, 12 elements, 35.483 mm, f/1.8

- lens: US9851530B2/example-3
- source: US9851530B2
- example: Example 3, TABLE-US-00005 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.483
- f_number: 1.8
- half_field_deg: 13.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements with spherical surfaces only. The focal length is 35.483 mm at f/1.8, with a half field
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
| 1 | 109.00319 | 3.003 | 1.72916 / 54.68 | element 1 |
| 2 | -188.02387 | 0.1 | air |  |
| 3 | 24.30372 | 2.368 | 1.80518 / 25.42 | element 2 |
| 4 | 16.0398 | 4.032 | air |  |
| 5 | 17.06331 | 5.045 | 1.89286 / 20.36 | element 3 |
| 6 | 18.97841 | 5.792 | air |  |
| 7 | infinity | 1.714 | air | stop |
| 8 | -49.87089 | 1 | 1.84666 / 23.78 | element 4 |
| 9 | 42.83703 | 3.74 | air |  |
| 10 | -13.31238 | 2.246 | 1.84666 / 23.78 | element 5 |
| 11 | 130.60979 | 5.193 | 1.755 / 52.32 | element 6 |
| 12 | -20.14849 | 0.1 | air |  |
| 13 | -577.0783 | 3.897 | 2.00272 / 19.32 | element 7 |
| 14 | -32.43949 | 12.789 | air |  |
| 15 | 30.1026 | 8.999 | 1.497 / 81.61 | element 8 |
| 16 | -43.63697 | 1.32 | 1.9165 / 31.6 | element 9 |
| 17 | -120.9643 | 13.368 | air |  |
| 18 | 33.8796 | 3.434 | 1.9165 / 31.6 | element 10 |
| 19 | 16.41663 | 6.6 | 1.497 / 81.54 | element 11 |
| 20 | 180.00359 | 2 | air |  |
| 21 | 38.32929 | 3 | 1.51633 / 64.14 | element 12 |
| 22 | 143.99584 | 2 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | 13.59 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.483 | mm | 0.142 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
