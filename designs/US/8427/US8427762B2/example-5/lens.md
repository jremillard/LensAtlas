# Telephoto lens, 14 elements, 196 mm, f/2.05

- lens: US8427762B2/example-5
- source: US8427762B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 196
- f_number: 2.05
- half_field_deg: 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including the optical system". It has 14 elements with spherical surfaces only. The focal length is
196 mm at f/2.05, with a half field of 6.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 244.543 | 5.32 | 1.80809 / 22.8 | element 1 |
| 2 | 687.255 | 11.15 | air |  |
| 3 | 94.528 | 13.49 | 1.55332 / 71.7 | element 2 |
| 4 | 549.175 | 1.57 | air |  |
| 5 | 69.36 | 16.6 | 1.55332 / 71.7 | element 3 |
| 6 | -1621.211 | 0.24 | air |  |
| 7 | -1485.693 | 4.1 | 1.65412 / 39.7 | element 4 |
| 8 | 54.425 | 4 | air |  |
| 9 | 77.744 | 3.5 | 1.8061 / 33.3 | element 5 |
| 10 | 42.647 | 13.11 | 1.59282 / 68.6 | element 6 |
| 11 | 143.687 | 7.66 | air |  |
| 12 | infinity | 6.71 | air | stop |
| 13 | -549.022 | 4.48 | 1.84666 / 23.9 | element 7 |
| 14 | -213.667 | 2.4 | 1.51742 / 52.4 | element 8 |
| 15 | 54.543 | 27.69 | air |  |
| 16 | 191.78 | 2 | 1.84666 / 23.9 | element 9 |
| 17 | 34.12 | 9.91 | 1.83481 / 42.7 | element 10 |
| 18 | -317.293 | 2.5 | air |  |
| 19 | -1019.681 | 8.6 | 1.84666 / 23.9 | element 11 |
| 20 | -35.399 | 2.03 | 1.8061 / 33.3 | element 12 |
| 21 | 62.163 | 8.36 | air |  |
| 22 | 72.771 | 11.17 | 1.834 / 37.2 | element 13 |
| 23 | -39.474 | 2.3 | 1.804 / 46.6 | element 14 |
| 24 | -638.374 | 2.41 | air |  |
| 25 | infinity | 2.2 | 1.51633 / 64.1 |  |
| 26 | infinity | 50 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 196 | mm | 0.784 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 50 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.3 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
