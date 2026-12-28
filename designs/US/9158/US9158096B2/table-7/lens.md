# Telephoto lens, 10 elements, 44.8 mm, f/1.8

- lens: US9158096B2/table-7
- source: US9158096B2
- example: Table 7, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 44.8
- f_number: 1.8
- half_field_deg: 6.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by RICOH IMAGING COMPANY, LTD. from the patent "Large-aperture telephoto lens
system". It has 10 elements with spherical surfaces only. The focal length is 44.8 mm at f/1.8, with
a half field of 6.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.937 | 1 | 1.816 / 46.6 | element 1 |
| 2 | 20.952 | 0.353 | air |  |
| 3 | 21.681 | 6.007 | 1.48749 / 70.4 | element 2 |
| 4 | -731.612 | 0.2 | air |  |
| 5 | 26.806 | 3.62 | 1.497 / 81.6 | element 3 |
| 6 | 76.588 | 0.2 | air |  |
| 7 | 15.104 | 6.598 | 1.497 / 81.6 | element 4 |
| 8 | 24814.531 | 1.952 | air |  |
| 9 | 695.831 | 1 | 1.60342 / 38 | element 5 |
| 10 | 9.972 | 2.959 | air |  |
| 11 | 13.841 | 2.68 | 1.7725 / 49.6 | element 6 |
| 12 | 88.709 | 2 | air |  |
| 13 | 51.14 | 1.957 | 1.84666 / 23.8 | element 7 |
| 14 | -18.273 | 0.968 | 1.8061 / 40.7 | element 8 |
| 15 | 9.042 | 3.631 | air |  |
| 16 | infinity | 1.886 | air | stop |
| 17 | -192.643 | 0.8 | 1.72825 / 28.3 | element 9 |
| 18 | 14.243 | 2.025 | 1.744 / 44.9 | element 10 |
| 19 | -23.149 | 7.5 | air |  |
| 20 | infinity | 1.1 | 1.51633 / 64.1 |  |
| 21 | infinity | 2.335766 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 44.8 | mm | 0.179 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.34 | mm | 0.0224 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 6.2 deg | 5 | mm | 0.1 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
