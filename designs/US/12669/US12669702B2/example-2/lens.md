# Camera lens, 15 elements, 34.09 mm, f/1.45

- lens: US12669702B2/example-2
- source: US12669702B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.09
- f_number: 1.45
- half_field_deg: 32.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus".
It has 15 elements and 2 aspheric surfaces. The focal length is 34.09 mm at f/1.45, with a half
field of 32.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.572 | 2 | 1.58313 / 59.4 | element 1 |
| 2 | 34.245 | 9.15 | air | asphere |
| 3 | -30.59 | 1.2 | 1.56732 / 42.8 | element 2 |
| 4 | 53.915 | 2.3 | air |  |
| 5 | 62.944 | 11.42 | 1.83481 / 42.7 | element 3 |
| 6 | -23.941 | 1.4 | 1.85478 / 24.8 | element 4 |
| 7 | -47.25 | 3.03 | air |  |
| 8 | 57.044 | 4.07 | 1.92286 / 20.9 | element 5 |
| 9 | -2074.345 | 0.99 | air |  |
| 10 | 30.498 | 3.7 | 1.59522 / 67.7 | element 6 |
| 11 | 58.291 | 1.2 | 1.85478 / 24.8 | element 7 |
| 12 | 27.083 | 5.61 | air |  |
| 13 | infinity | 10.38 | air | stop |
| 14 | -27.657 | 5.45 | 1.43875 / 94.7 | element 8 |
| 15 | -15.312 | 1 | 1.77047 / 29.7 | element 9 |
| 16 | -76.877 | 0.15 | air |  |
| 17 | 78.338 | 10.14 | 1.497 / 81.5 | element 10 |
| 18 | -26.67 | 0.15 | air |  |
| 19 | -351.94 | 4.9 | 1.804 / 46.5 | element 11, asphere |
| 20 | -39.592 | 1 | air |  |
| 21 | 65.421 | 7.46 | 2.001 / 29.1 | element 12 |
| 22 | -63.24 | 1.2 | 1.738 / 32.3 | element 13 |
| 23 | 35.661 | 6.94 | air |  |
| 24 | -52.972 | 1 | 1.6134 / 44.3 | element 14 |
| 25 | 110.397 | 0.2 | air |  |
| 26 | 59.973 | 4.12 | 1.59522 / 67.7 | element 15 |
| 27 | 1144.661 | 13.67 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 2.12964E-06 | -1.52028E-09 | 1.93728E-11 | 0 |
| 19 | 0 | -8.83374E-06 | -2.00315E-09 | -1.99539E-12 | -1.41539E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.09 | mm | 0.136 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.4 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 19.7754): the printed height is that without distortion.
