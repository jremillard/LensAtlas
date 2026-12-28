# Telephoto lens, 15 elements, 103 mm, f/2.92

- lens: US7864451B2/example-3
- source: US7864451B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 103
- f_number: 2.92
- half_field_deg: 11.86
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image pickup apparatus
including the same". It has 15 elements with spherical surfaces only. The focal length is 103 mm at
f/2.92, with a half field of 11.86 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.86 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.942 | 5.89 | 1.72916 / 54.7 | element 1 |
| 2 | -142.878 | 0.15 | air |  |
| 3 | 46.758 | 5.21 | 1.72916 / 54.7 | element 2 |
| 4 | 230.168 | 2.57 | air |  |
| 5 | -148.763 | 1.8 | 1.801 / 35 | element 3 |
| 6 | 42.577 | 0.73 | air |  |
| 7 | 39.606 | 6.31 | 1.497 / 81.5 | element 4 |
| 8 | -104.794 | 1.31 | air |  |
| 9 | -2039.621 | 1.4 | 1.72047 / 34.7 | element 5 |
| 10 | 26.382 | 4.87 | air |  |
| 11 | -58.839 | 1.3 | 1.53172 / 48.8 | element 6 |
| 12 | 31.229 | 4.4 | 1.84666 / 23.9 | element 7 |
| 13 | -1411.125 | 20.23 | air |  |
| 14 | -770.878 | 2.2 | 1.83481 / 42.7 | element 8 |
| 15 | -150.612 | 1.5 | air |  |
| 16 | infinity | 2.14 | air |  |
| 17 | infinity | 22.21 | air | stop |
| 18 | 135.63 | 4 | 1.64 / 60.1 | element 9 |
| 19 | -65.904 | 0.5 | air |  |
| 20 | 64.131 | 5.72 | 1.72916 / 54.7 | element 10 |
| 21 | -59.208 | 2 | 1.84666 / 23.9 | element 11 |
| 22 | 166.52 | 3 | air |  |
| 23 | -250.206 | 2.9 | 1.84666 / 23.8 | element 12 |
| 24 | -71.103 | 1.45 | 1.71999 / 50.2 | element 13 |
| 25 | 39.068 | 9.52 | air |  |
| 26 | -59.01 | 2.4 | 1.53172 / 48.8 | element 14 |
| 27 | -109.061 | 0.15 | air |  |
| 28 | 88.965 | 4.2 | 1.7432 / 49.3 | element 15 |
| 29 | -144.327 | 44.41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 103 | mm | 0.412 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 44.41 | mm | 0.178 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 11.86 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 22.1114): the printed height is that without distortion.
