# Camera lens, 20 elements, 99.7 mm, f/2.92

- lens: US11467385B2/example-1
- source: US11467385B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.7
- f_number: 2.92
- half_field_deg: 12.24
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
including the same". It has 20 elements with spherical surfaces only. The focal length is 99.7 mm at
f/2.92, with a half field of 12.24 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.041 | 4.96 | 2.00069 / 25.5 | element 1 |
| 2 | -298.226 | 1.2 | 1.53172 / 48.8 | element 2 |
| 3 | 40.529 | 3.2 | air |  |
| 4 | 76.747 | 6.59 | 1.59522 / 67.7 | element 3 |
| 5 | -118.732 | 0.15 | air |  |
| 6 | 130.015 | 7.45 | 1.60311 / 60.6 | element 4 |
| 7 | -46.212 | 1.2 | 2.00069 / 25.5 | element 5 |
| 8 | -374.729 | 0.2 | air |  |
| 9 | 39.827 | 6.48 | 1.497 / 81.5 | element 6 |
| 10 | -98.026 | 1 | air |  |
| 11 | -142.559 | 1.2 | 1.83481 / 42.7 | element 7 |
| 12 | 33.718 | 3.8 | air |  |
| 13 | -73.427 | 1.2 | 1.7432 / 49.3 | element 8 |
| 14 | 33.507 | 4.63 | 1.8081 / 22.8 | element 9 |
| 15 | infinity | 21.24 | air |  |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 1.11 | air | stop |
| 18 | 328.213 | 3.59 | 1.61997 / 63.9 | element 10 |
| 19 | -59.848 | 22.07 | air |  |
| 20 | 69.543 | 4.29 | 1.59522 / 67.7 | element 11 |
| 21 | -76.731 | 0.2 | air |  |
| 22 | 61.23 | 5.38 | 1.603 / 65.4 | element 12 |
| 23 | -38.999 | 2 | 1.76182 / 26.5 | element 13 |
| 24 | -310.133 | 1 | air |  |
| 25 | 633.353 | 1.2 | 1.801 / 35 | element 14 |
| 26 | 27.848 | 2.84 | air |  |
| 27 | 35.158 | 1.38 | 1.48749 / 70.2 | element 15 |
| 28 | 40.315 | 2.85 | 1.48749 / 70.2 | element 16 |
| 29 | 165.151 | 6.6 | air |  |
| 30 | -103.219 | 4.57 | 1.8081 / 22.8 | element 17 |
| 31 | -24.96 | 1.2 | 1.48749 / 70.2 | element 18 |
| 32 | 44.976 | 8.95 | air |  |
| 33 | -21.059 | 1.2 | 1.618 / 63.3 | element 19 |
| 34 | -56.682 | 0.2 | air |  |
| 35 | 58.438 | 4.39 | 1.60311 / 60.6 | element 20 |
| 36 | -447.212 | 23.38 | air |  |
| 37 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 38 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.7 | mm | 0.399 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 24.74 | mm | 0.099 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.24 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
