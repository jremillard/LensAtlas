# Telephoto lens, 18 elements, 588 mm, f/4.12

- lens: US11150466B2/example-4
- source: US11150466B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 588
- f_number: 4.12
- half_field_deg: 2.11
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 18 elements with spherical surfaces only. The focal length is 588 mm at
f/4.12, with a half field of 2.11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.11 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 228.503 | 15.36 | 1.437 / 95.1 | element 1 |
| 2 | -2577.136 | 162.01 | air |  |
| 3 | 131.311 | 15.04 | 1.437 / 95.1 | element 2 |
| 4 | -260.464 | 0 | air |  |
| 5 | -260.464 | 1.6 | 1.834 / 37.34 | element 3 |
| 6 | 226.189 | 0.25 | air |  |
| 7 | 92.135 | 10.96 | 1.437 / 95.1 | element 4 |
| 8 | 385.486 | 45.08 | air |  |
| 9 | 75.184 | 4.17 | 1.84666 / 23.88 | element 5 |
| 10 | 116.037 | 0.15 | air |  |
| 11 | 89.11 | 2 | 1.8042 / 46.5 | element 6 |
| 12 | 40.121 | 11.55 | 1.437 / 95.1 | element 7 |
| 13 | 188.425 | 7.9 | air |  |
| 14 | infinity | 3.59 | air | stop |
| 15 | 357.665 | 1.6 | 1.59349 / 67 | element 8 |
| 16 | 60.453 | 32.67 | air |  |
| 17 | 234.16 | 1.5 | 1.89286 / 20.36 | element 9 |
| 18 | 51.127 | 4.79 | 1.738 / 32.26 | element 10 |
| 19 | -323.381 | 1 | air |  |
| 20 | 77.098 | 4.01 | 1.80518 / 25.46 | element 11 |
| 21 | -115.926 | 1.3 | 1.59349 / 67 | element 12 |
| 22 | 42.855 | 4.05 | air |  |
| 23 | -103.664 | 1.3 | 1.816 / 46.62 | element 13 |
| 24 | 84.006 | 3.91 | air |  |
| 25 | 73.632 | 2.85 | 1.85478 / 24.8 | element 14 |
| 26 | -4292.626 | 44.64 | air |  |
| 27 | 81.078 | 6.3 | 1.66565 / 35.64 | element 15 |
| 28 | -115.382 | 1.5 | 1.89286 / 20.36 | element 16 |
| 29 | 330.497 | 21.01 | air |  |
| 30 | -342.026 | 2.2 | 1.92119 / 23.96 | element 17 |
| 31 | 183.841 | 5.54 | air |  |
| 32 | 100.062 | 4.98 | 1.61293 / 37 | element 18 |
| 33 | 1575.517 | 40.24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 588 | mm | 2.35 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.11 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
