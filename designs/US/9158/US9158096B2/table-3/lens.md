# Telephoto lens, 10 elements, 44.73 mm, f/1.8

- lens: US9158096B2/table-3
- source: US9158096B2
- example: Table 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.73
- f_number: 1.8
- half_field_deg: 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by RICOH IMAGING COMPANY, LTD. from the patent "Large-aperture telephoto lens
system". It has 10 elements with spherical surfaces only. The focal length is 44.73 mm at f/1.8,
with a half field of 6.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.211 | 2.973 | 1.48749 / 70.4 | element 1 |
| 2 | -1236.44 | 0.2 | air |  |
| 3 | 32.913 | 3.778 | 1.497 / 81.6 | element 2 |
| 4 | 136.656 | 0.1 | air |  |
| 5 | 17.053 | 5.349 | 1.497 / 81.6 | element 3 |
| 6 | 88.754 | 2.202 | air |  |
| 7 | 90.994 | 1 | 1.62588 / 35.7 | element 4 |
| 8 | 11.932 | 5.472 | air |  |
| 9 | 13.158 | 0.8 | 1.83481 / 42.7 | element 5 |
| 10 | 8.233 | 4.123 | 1.7433 / 49.2 | element 6 |
| 11 | 57.037 | 2 | air |  |
| 12 | 351.022 | 2.428 | 1.834 / 37.3 | element 7 |
| 13 | -10.127 | 1 | 1.83481 / 42.7 | element 8 |
| 14 | 9.386 | 3.298 | air |  |
| 15 | infinity | 1.563 | air | stop |
| 16 | -131.531 | 0.8 | 1.8061 / 33.3 | element 9 |
| 17 | 15.708 | 2 | 1.883 / 40.8 | element 10 |
| 18 | -17.006 | 8 | air |  |
| 19 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 20 | infinity | 2.966266 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.73 | mm | 0.179 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.97 | mm | 0.0224 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.2 deg | 5 | mm | 0.1 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
