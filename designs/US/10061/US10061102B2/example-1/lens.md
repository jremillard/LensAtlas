# Camera lens, 9 elements, 34.976 mm, f/1.81

- lens: US10061102B2/example-1
- source: US10061102B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.976
- f_number: 1.81
- half_field_deg: 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 9
elements with spherical surfaces only. The focal length is 34.976 mm at f/1.81, with a half field of
13.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.98481 | 6.942 | 1.9165 / 31.6 | element 1 |
| 2 | 91.11936 | 8.698 | air |  |
| 3 | 39.43817 | 4.091 | 1.80809 / 22.76 | element 2 |
| 4 | 14.06533 | 6.601 | air |  |
| 5 | infinity | 9.721 | air | stop |
| 6 | -10.99802 | 0.75 | 1.92286 / 20.88 | element 3 |
| 7 | -61.01086 | 1.444 | air |  |
| 8 | -61.03421 | 5.881 | 1.6516 / 58.55 | element 4 |
| 9 | -14.95599 | 4.207 | air |  |
| 10 | -183.93957 | 3.545 | 1.89286 / 20.36 | element 5 |
| 11 | -31.19526 | 9.4 | air |  |
| 12 | 35.97706 | 6.554 | 1.51633 / 64.14 | element 6 |
| 13 | -40.62468 | 0.75 | 1.80518 / 25.42 | element 7 |
| 14 | -260.78743 | 20.873 | air |  |
| 15 | 31.59658 | 0.75 | 1.84666 / 23.78 | element 8 |
| 16 | 16.68808 | 6.851 | 1.497 / 81.54 | element 9 |
| 17 | -164.97752 | 4.1 | air |  |
| 18 | infinity | 1.431 | 1.51633 / 64.14 |  |
| 19 | infinity | 9.656 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.976 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
