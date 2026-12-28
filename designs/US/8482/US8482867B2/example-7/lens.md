# Camera lens, 8 elements, 46.63 mm, f/1.84

- lens: US8482867B2/example-7
- source: US8482867B2
- example: Example 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.63
- f_number: 1.84
- half_field_deg: 13.49
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporting the same". It has 8 elements with spherical surfaces only. The focal length
is 46.63 mm at f/1.84, with a half field of 13.49 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.495 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.023 | 3.3 | 1.816 / 46.62 | element 1 |
| 2 | -565.225 | 0.1 | air |  |
| 3 | 41.851 | 4.49 | 1.59282 / 68.62 | element 2 |
| 4 | -71.032 | 1 | 2.00069 / 25.46 | element 3 |
| 5 | 120.818 | 2.1 | air |  |
| 6 | infinity | 1.91 | air | stop |
| 7 | -263.487 | 1 | 1.51742 / 52.43 | element 4 |
| 8 | 18.674 | 3 | 1.80518 / 25.42 | element 5 |
| 9 | 20.594 | 21.41 | air |  |
| 10 | 60.394 | 3.04 | 1.816 / 46.62 | element 6 |
| 11 | -45.96 | 0.1 | air |  |
| 12 | 26.632 | 4.91 | 1.59282 / 68.62 | element 7 |
| 13 | 115.266 | 4.04 | air |  |
| 14 | -65.825 | 1 | 1.74077 / 27.79 | element 8 |
| 15 | 26.799 | 9 | air |  |
| 16 | infinity | 0.65 | 1.51633 / 64.14 |  |
| 17 | infinity | 0.85 | air |  |
| 18 | infinity | 0.82 | 1.54424 / 70.86 |  |
| 19 | infinity | 0.76 | 1.513 / 61.08 |  |
| 20 | infinity | 1.08 | 1.54424 / 70.86 |  |
| 21 | infinity | 0.45 | air |  |
| 22 | infinity | 0.8 | 1.507 / 63.38 |  |
| 23 | infinity | 0.75 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 46.63 | mm | 0.187 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.495 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
