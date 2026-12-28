# Camera lens, 12 elements, 70.5 mm, f/2.06

- lens: US11480774B2/example-5
- source: US11480774B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 70.5
- f_number: 2.06
- half_field_deg: 17.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 12 elements with spherical surfaces only. The focal length is 70.5 mm at f/2.06,
with a half field of 17.06 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.06 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.786 | 3.28 | 1.618 / 63.4 | element 1 |
| 2 | -246.681 | 0.44 | air |  |
| 3 | 47.383 | 2.54 | 1.618 / 63.4 | element 2 |
| 4 | 73.887 | 10.79 | air |  |
| 5 | 35.467 | 3.79 | 1.59282 / 68.6 | element 3 |
| 6 | 124.087 | 2.75 | air |  |
| 7 | -111.848 | 1.13 | 1.64769 / 33.8 | element 4 |
| 8 | 34.39 | 4.52 | air |  |
| 9 | infinity | 2.29 | air | stop |
| 10 | 178.572 | 1.14 | 1.84666 / 23.8 | element 5 |
| 11 | 36.744 | 4.69 | 1.91082 / 35.3 | element 6 |
| 12 | -68.645 | 2.29 | air |  |
| 13 | -79.997 | 1.04 | 1.72047 / 34.7 | element 7 |
| 14 | 49.549 | 0.5 | air |  |
| 15 | 74.169 | 1.92 | 1.83481 / 42.7 | element 8 |
| 16 | -1706.731 | 2.17 | air |  |
| 17 | -160.149 | 1.99 | 1.95906 / 17.5 | element 9 |
| 18 | -51.113 | 1.24 | air |  |
| 19 | -56.641 | 0.94 | 1.738 / 32.3 | element 10 |
| 20 | 56.641 | 5.67 | air |  |
| 21 | 50.199 | 9.35 | 1.83481 / 42.7 | element 11 |
| 22 | -55.426 | 10.9 | air |  |
| 23 | -32.731 | 1.6 | 1.84666 / 23.8 | element 12 |
| 24 | -91.287 | 17.89 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70.5 | mm | 0.282 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 17.89 | mm | 0.0716 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 17.06 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
