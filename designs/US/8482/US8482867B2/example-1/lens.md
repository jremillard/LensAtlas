# Camera lens, 8 elements, 39.52 mm, f/1.84

- lens: US8482867B2/example-1
- source: US8482867B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.52
- f_number: 1.84
- half_field_deg: 15.71
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporting the same". It has 8 elements with spherical surfaces only. The focal length
is 39.52 mm at f/1.84, with a half field of 15.71 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.705 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.765 | 3.43 | 1.816 / 46.62 | element 1 |
| 2 | 4789.512 | 0.1 | air |  |
| 3 | 22.665 | 5.15 | 1.59282 / 68.63 | element 2 |
| 4 | -68.251 | 1 | 2.00069 / 25.46 | element 3 |
| 5 | 360.227 | 1.33 | air |  |
| 6 | infinity | 1.38 | air | stop |
| 7 | 108.885 | 1 | 1.5927 / 35.31 | element 4 |
| 8 | 21.893 | 1.78 | air |  |
| 9 | -67.118 | 0.99 | 1.51823 / 58.9 | element 5 |
| 10 | 17.207 | 10.16 | air |  |
| 11 | 67.696 | 2.46 | 1.7725 / 49.6 | element 6 |
| 12 | -50.277 | 0.1 | air |  |
| 13 | 39.865 | 3.67 | 1.59282 / 68.63 | element 7 |
| 14 | -32.036 | 3.54 | air |  |
| 15 | -27.971 | 1 | 1.5927 / 35.31 | element 8 |
| 16 | 102.879 | 8.99 | air |  |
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
| f | focal length |  | 39.52 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 15.705 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
