# Telephoto lens, 19 elements, 296.636 mm, f/4.13

- lens: US9395520B2/example-3
- source: US9395520B2
- example: Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 296.636
- f_number: 4.13
- half_field_deg: 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Single focal length lens system and image
pickup apparatus using the same". It has 19 elements with spherical surfaces only. The focal length
is 296.636 mm at f/4.13, with a half field of 2.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80 | 6.5 | 1.48749 / 70.23 | element 1 |
| 2 | 163.286 | 8.7 | air |  |
| 3 | 67.218 | 12 | 1.48749 / 70.23 | element 2 |
| 4 | -1613.765 | 2 | 1.7725 / 49.6 | element 3 |
| 5 | 219.58 | 26.2 | air |  |
| 6 | 65.771 | 2 | 1.8044 / 39.59 | element 4 |
| 7 | 35.383 | 11.5 | 1.43875 / 94.93 | element 5 |
| 8 | -297.854 | 1 | air |  |
| 9 | infinity | 0.1 | air |  |
| 10 | 46.341 | 7.3 | 1.43875 / 94.93 | element 6 |
| 11 | -244.075 | 2 | 1.755 / 52.32 | element 7 |
| 12 | 86.236 | 1.6 | air |  |
| 13 | infinity | 1 | air |  |
| 14 | -155.994 | 2 | 1.834 / 37.16 | element 8 |
| 15 | 43.082 | 6.005 | 1.74 / 28.3 | element 9 |
| 16 | -186.865 | 0 | air |  |
| 17 | infinity | 10.058 | air |  |
| 18 | infinity | 12.186 | air | stop |
| 19 | 151.273 | 2.2 | 1.84666 / 23.78 | element 10 |
| 20 | -169.72 | 0.1 | air |  |
| 21 | -169.72 | 0.9 | 1.804 / 46.57 | element 11 |
| 22 | 27.611 | 20.399 | air |  |
| 23 | 31.737 | 1 | 1.92286 / 18.9 | element 12 |
| 24 | 22.839 | 4.9 | 1.57135 / 52.95 | element 13 |
| 25 | -187.931 | 0.1 | air |  |
| 26 | infinity | 3.272 | air |  |
| 27 | 78.111 | 3.3 | 1.84666 / 23.78 | element 14 |
| 28 | -49.169 | 0.1 | air |  |
| 29 | -49.169 | 0.9 | 1.7725 / 49.6 | element 15 |
| 30 | 19.331 | 4.379 | air |  |
| 31 | -27.665 | 0.8 | 1.72916 / 54.68 | element 16 |
| 32 | 188.751 | 3.3 | air |  |
| 33 | 71.535 | 3.85 | 1.6668 / 33.05 | element 17 |
| 34 | -73.227 | 1 | air |  |
| 35 | 51.022 | 8.1 | 1.53172 / 48.84 | element 18 |
| 36 | -24.541 | 1.5 | 1.92286 / 18.9 | element 19 |
| 37 | -35.734 | 32.819626 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 296.636 | mm | 1.19 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 32.811 | mm | 0.148 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.15 deg | 11.45 | mm | 0.229 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (calculated 11.0724): the printed height may be that of the image sensor,
  or a rounded field angle.
