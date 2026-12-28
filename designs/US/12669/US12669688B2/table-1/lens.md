# Camera lens, 8 elements, 16.2 mm, f/1.4

- lens: US12669688B2/table-1
- source: US12669688B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.2
- f_number: 1.4
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by TAIWAN SPACE AGENCY from the patent "Imaging lens system for tracking celestial
body". It has 8 elements with spherical surfaces only. The focal length is 16.2 mm at f/1.4, with a
half field of 14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.992 | 0.88 | 1.603 / 38 | element 1 |
| 2 | 13.361 | 1.71 | air |  |
| 3 | 18.483 | 3.84 | 1.785 / 44.2 | element 2 |
| 4 | -212.375 | 0.3 | air |  |
| 5 | 9.281 | 5.81 | 1.691 / 54.8 | element 3 |
| 6 | 236.409 | 0.52 | air |  |
| 7 | infinity | 0.58 | air | stop |
| 8 | -57.688 | 0.88 | 1.688 / 31 | element 4 |
| 9 | 6.539 | 0.91 | air |  |
| 10 | 15.086 | 0.88 | 1.698 / 30.1 | element 5 |
| 11 | 8.716 | 0.74 | air |  |
| 12 | 8.938 | 4.05 | 1.882 / 40.7 | element 6 |
| 13 | -14.313 | 0.82 | air |  |
| 14 | -8.645 | 0.88 | 1.698 / 30.1 | element 7 |
| 15 | 8.645 | 0.59 | air |  |
| 16 | 10.94 | 4.12 | 1.882 / 40.7 | element 8 |
| 17 | -16.676 | 3.0163 | air |  |
| 18 | infinity | 0.4 | 1.523 / 54.4 |  |
| 19 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.2 | mm | 0.0648 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
