# Camera lens, 10 elements, 99.8 mm, f/2.06

- lens: US11480774B2/example-4
- source: US11480774B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 99.8
- f_number: 2.06
- half_field_deg: 12.23
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus having
the same". It has 10 elements with spherical surfaces only. The focal length is 99.8 mm at f/2.06,
with a half field of 12.23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.263 | 3.83 | 1.6516 / 58.5 | element 1 |
| 2 | 649.651 | 0.6 | air |  |
| 3 | 57.682 | 4.08 | 1.497 / 81.5 | element 2 |
| 4 | 132.836 | 17.77 | air |  |
| 5 | 42.816 | 5.23 | 1.497 / 81.5 | element 3 |
| 6 | 1608.281 | 2.27 | air |  |
| 7 | -249.792 | 1.4 | 1.69895 / 30.1 | element 4 |
| 8 | 35.205 | 9.28 | air |  |
| 9 | infinity | 2.76 | air | stop |
| 10 | 1240.892 | 1.4 | 1.59551 / 39.2 | element 5 |
| 11 | 49.699 | 5.11 | 1.90043 / 37.4 | element 6 |
| 12 | -136.36 | 1.5 | air |  |
| 13 | -81.577 | 1.24 | 1.72047 / 34.7 | element 7 |
| 14 | 53.156 | 9.26 | air |  |
| 15 | 74.049 | 7.7 | 1.8061 / 33.3 | element 8 |
| 16 | -59.784 | 18.1 | air |  |
| 17 | -44.83 | 1.84 | 1.84666 / 23.8 | element 9 |
| 18 | -305.078 | 0.5 | air |  |
| 19 | 400 | 2.51 | 2.001 / 29.1 | element 10 |
| 20 | -326.852 | 21.99 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 99.8 | mm | 0.399 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 21.99 | mm | 0.088 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.23 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
