# Camera lens, 8 elements, 44.23 mm, f/1.84

- lens: US8482867B2/example-3
- source: US8482867B2
- example: Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.23
- f_number: 1.84
- half_field_deg: 14.11
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporting the same". It has 8 elements with spherical surfaces only. The focal length
is 44.23 mm at f/1.84, with a half field of 14.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.105 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.809 | 3.78 | 1.816 / 46.62 | element 1 |
| 2 | -907.405 | 0.1 | air |  |
| 3 | 26.975 | 4.19 | 1.59282 / 68.63 | element 2 |
| 4 | -106.315 | 1 | 2.00069 / 25.46 | element 3 |
| 5 | 80.103 | 1.9 | air |  |
| 6 | infinity | 1.39 | air | stop |
| 7 | 32.93 | 1 | 1.5927 / 35.31 | element 4 |
| 8 | 20.677 | 2.43 | air |  |
| 9 | -46.936 | 0.99 | 1.51633 / 64.14 | element 5 |
| 10 | 19.852 | 11.6 | air |  |
| 11 | -933.621 | 1.94 | 1.7725 / 49.6 | element 6 |
| 12 | -44.683 | 0.1 | air |  |
| 13 | 32.4 | 3.85 | 1.59282 / 68.63 | element 7 |
| 14 | -37.244 | 6.17 | air |  |
| 15 | -30.511 | 1 | 1.6398 / 34.46 | element 8 |
| 16 | 162.77 | 8.99 | air |  |
| 17 | infinity | 0.65 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.85 | air |  |
| 19 | infinity | 0.82 | 1.54424 / 70.86 |  |
| 20 | infinity | 0.76 | 1.513 / 61.08 |  |
| 21 | infinity | 1.08 | 1.54424 / 70.86 |  |
| 22 | infinity | 0.45 | air |  |
| 23 | infinity | 0.8 | 1.507 / 63.38 |  |
| 24 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.23 | mm | 0.177 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.105 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
