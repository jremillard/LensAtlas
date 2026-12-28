# Camera lens, 17 elements, 87.82 mm, f/2.92

- lens: US11256062B2/example-1
- source: US11256062B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.82
- f_number: 2.92
- half_field_deg: 13.84
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 17 elements with spherical surfaces only. The focal length is 87.82 mm at f/2.92, with a half
field of 13.84 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.836 | 4.87 | 1.76385 / 48.5 | element 1 |
| 2 | -220.851 | 0.55 | air |  |
| 3 | 57.376 | 6.34 | 1.497 / 81.5 | element 2 |
| 4 | -107.096 | 0.03 | air |  |
| 5 | -106.162 | 1.3 | 1.72825 / 28.5 | element 3 |
| 6 | 38.926 | 0.3 | air |  |
| 7 | 42.516 | 4.61 | 1.59282 / 68.6 | element 4 |
| 8 | -620.513 | 0.15 | air |  |
| 9 | 40.421 | 2.85 | 1.72916 / 54.7 | element 5 |
| 10 | 164.248 | 1.76 | air |  |
| 11 | -277.848 | 0.9 | 1.8707 / 40.7 | element 6 |
| 12 | 25.829 | 4.07 | air |  |
| 13 | -43.761 | 0.85 | 1.72916 / 54.7 | element 7 |
| 14 | 39.787 | 3.03 | 1.95906 / 17.5 | element 8 |
| 15 | -524.319 | 16.87 | air |  |
| 16 | 132.128 | 5.64 | 1.58313 / 59.4 | element 9 |
| 17 | -27.93 | 1.05 | 2.0509 / 26.9 | element 10 |
| 18 | -42.695 | 1.9 | air |  |
| 19 | infinity | 23.74 | air | stop |
| 20 | 75.644 | 0.95 | 2.0509 / 26.9 | element 11 |
| 21 | 33.694 | 5.84 | 1.7725 / 49.6 | element 12 |
| 22 | -62.013 | 1.74 | air |  |
| 23 | 45.773 | 2.45 | 1.72916 / 54.7 | element 13 |
| 24 | 136.036 | 1.66 | air |  |
| 25 | 74.978 | 3.73 | 1.8081 / 22.8 | element 14 |
| 26 | -65.999 | 1 | 1.90043 / 37.4 | element 15 |
| 27 | 32.69 | 17.63 | air |  |
| 28 | -28.701 | 1 | 1.738 / 32.3 | element 16 |
| 29 | 116.59 | 0.15 | air |  |
| 30 | 42.289 | 6.84 | 1.497 / 81.5 | element 17 |
| 31 | -151.59 | 20.02 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.82 | mm | 0.351 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 20.02 | mm | 0.0801 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.84 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
