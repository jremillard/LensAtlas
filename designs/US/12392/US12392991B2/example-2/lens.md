# Camera lens, 15 elements, 101.78 mm, f/1.85

- lens: US12392991B2/example-2
- source: US12392991B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 101.78
- f_number: 1.85
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 15 elements with spherical surfaces only. The focal length is 101.78 mm at
f/1.85, with a half field of 12 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.657 | 7.33 | 1.84666 / 23.8 | element 1 |
| 2 | 409.336 | 0.2 | air |  |
| 3 | 40.298 | 9.91 | 1.497 / 81.5 | element 2 |
| 4 | 779.127 | 2.2 | 1.7552 / 27.5 | element 3 |
| 5 | 31.274 | 3.03 | air |  |
| 6 | 40.78 | 8.97 | 1.497 / 81.5 | element 4 |
| 7 | -103.5 | 1.6 | 1.85478 / 24.8 | element 5 |
| 8 | -806.192 | 2 | air |  |
| 9 | infinity | 2 | air | stop |
| 10 | -591.831 | 1.53 | 1.60311 / 60.6 | element 6 |
| 11 | 37.539 | 13.55 | air |  |
| 12 | 69.246 | 1.3 | 1.84666 / 23.9 | element 7 |
| 13 | 30.666 | 5.47 | 1.804 / 46.5 | element 8 |
| 14 | 6151.241 | 2 | air |  |
| 15 | 186.758 | 4.22 | 1.8081 / 22.8 | element 9 |
| 16 | -45.46 | 1.2 | 1.68893 / 31.1 | element 10 |
| 17 | 43.17 | 2.73 | air |  |
| 18 | -148.577 | 1.3 | 1.56732 / 42.8 | element 11 |
| 19 | 82.711 | 2.36 | air |  |
| 20 | 35.376 | 9.14 | 1.60311 / 60.6 | element 12 |
| 21 | -69.076 | 11.6 | air |  |
| 22 | -42.878 | 1.55 | 1.62004 / 36.3 | element 13 |
| 23 | 97.308 | 0.2 | air |  |
| 24 | 58.76 | 6.5 | 1.84666 / 23.8 | element 14 |
| 25 | -79.431 | 6.16 | air |  |
| 26 | -27.942 | 2 | 1.66672 / 48.3 | element 15 |
| 27 | -58.434 | 12 | air |  |
| 28 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 29 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 101.78 | mm | 0.407 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.39 | mm | 0.0536 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.0 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
