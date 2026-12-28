# Camera lens, 9 elements, 100 mm, f/2

- lens: US8427762B2/example-3
- source: US8427762B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 12.21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the optical system". It has 9 elements with spherical surfaces only. The focal length is
100 mm at f/2, with a half field of 12.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 138.034 | 3.52 | 1.84666 / 23.9 | element 1 |
| 2 | 738.082 | 0.15 | air |  |
| 3 | 47.229 | 6.86 | 1.59282 / 68.6 | element 2 |
| 4 | 227.689 | 0.15 | air |  |
| 5 | 35.26 | 7.38 | 1.59282 / 68.6 | element 3 |
| 6 | 155.898 | 0.89 | air |  |
| 7 | 196.102 | 2.91 | 1.76182 / 26.5 | element 4 |
| 8 | 26.967 | 8.51 | air |  |
| 9 | infinity | 3.18 | air | stop |
| 10 | -127.145 | 2.49 | 1.84666 / 23.9 | element 5 |
| 11 | -59.326 | 2 | 1.51742 / 52.4 | element 6 |
| 12 | 40.977 | 17.86 | air |  |
| 13 | 120.512 | 2 | 1.84666 / 23.9 | element 7 |
| 14 | 32.454 | 5.89 | 1.804 / 46.6 | element 8 |
| 15 | 108.894 | 7.18 | air |  |
| 16 | 73.726 | 6.76 | 1.90366 / 31.3 | element 9 |
| 17 | -185.255 | 42.27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 42.27 | mm | 0.169 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 12.21 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
