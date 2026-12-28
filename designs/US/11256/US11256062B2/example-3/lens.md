# Camera lens, 14 elements, 95.36 mm, f/2.92

- lens: US11256062B2/example-3
- source: US11256062B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 95.36
- f_number: 2.92
- half_field_deg: 12.78
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 14 elements with spherical surfaces only. The focal length is 95.36 mm at f/2.92, with a half
field of 12.78 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.78 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.562 | 5.96 | 1.61997 / 63.9 | element 1 |
| 2 | -108.83 | 0.5 | air |  |
| 3 | 51.135 | 4.21 | 1.59282 / 68.6 | element 2 |
| 4 | 524.98 | 1.35 | air |  |
| 5 | -119.027 | 1.2 | 2.00069 / 25.5 | element 3 |
| 6 | 180.43 | 1.5 | air |  |
| 7 | 76.44 | 2.82 | 1.59282 / 68.6 | element 4 |
| 8 | -2773.639 | 1.56 | air |  |
| 9 | 645.509 | 1 | 1.95375 / 32.3 | element 5 |
| 10 | 49.544 | 2.04 | air |  |
| 11 | -413.41 | 1 | 2.001 / 29.1 | element 6 |
| 12 | 30.426 | 4.22 | 1.95906 / 17.5 | element 7 |
| 13 | 518.367 | 29.38 | air |  |
| 14 | infinity | 0.75 | air | stop |
| 15 | 123.605 | 3.65 | 1.883 / 40.8 | element 8 |
| 16 | -76.877 | 0.2 | air |  |
| 17 | 64.331 | 5.67 | 1.67003 / 47.2 | element 9 |
| 18 | -38.033 | 1.1 | 1.95906 / 17.5 | element 10 |
| 19 | -90.082 | 2.21 | air |  |
| 20 | -107.861 | 4.72 | 1.95906 / 17.5 | element 11 |
| 21 | -33.963 | 1.5 | 1.72825 / 28.5 | element 12 |
| 22 | 54.658 | 27.03 | air |  |
| 23 | -27.65 | 1.5 | 1.883 / 40.8 | element 13 |
| 24 | -1214.212 | 0.15 | air |  |
| 25 | 106.154 | 4.1 | 1.53172 / 48.8 | element 14 |
| 26 | -81.52 | 15.84 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 95.36 | mm | 0.381 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.84 | mm | 0.0634 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.78 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, focal
  length.
- **Doubtful value** `ih` (calculated 22.1738): the printed height is that without distortion.
