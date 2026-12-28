# Camera lens, 8 elements, 46.95 mm, f/1.84

- lens: US8482867B2/example-9
- source: US8482867B2
- example: Example 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 46.95
- f_number: 1.84
- half_field_deg: 13.41
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Imaging Corp. from the patent "Imaging optical system, and imaging
apparatus incorporting the same". It has 8 elements with spherical surfaces only. The focal length
is 46.95 mm at f/1.84, with a half field of 13.41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.415 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.728 | 3.63 | 1.816 / 46.62 | element 1 |
| 2 | -296.362 | 0.1 | air |  |
| 3 | 28.253 | 5.23 | 1.59282 / 68.62 | element 2 |
| 4 | -77.351 | 1 | 1.84666 / 23.78 | element 3 |
| 5 | -6928.538 | 1 | 1.5927 / 35.31 | element 4 |
| 6 | 34.493 | 3.44 | air |  |
| 7 | infinity | 1.96 | air | stop |
| 8 | -98.588 | 0.99 | 1.497 / 81.54 | element 5 |
| 9 | 22.343 | 18.82 | air |  |
| 10 | 102.097 | 2.78 | 1.755 / 52.32 | element 6 |
| 11 | -54.433 | 0.1 | air |  |
| 12 | 30.424 | 3.96 | 1.59282 / 68.63 | element 7 |
| 13 | -69.822 | 5.79 | air |  |
| 14 | -43.217 | 1 | 1.68893 / 31.07 | element 8 |
| 15 | 36.958 | 8.98 | air |  |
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
| f | focal length |  | 46.95 | mm | 0.188 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.415 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
