# Telephoto lens, 17 elements, 499.265 mm, f/4.06

- lens: US9297984B2/example-4
- source: US9297984B2
- example: Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 499.265
- f_number: 4.06
- half_field_deg: 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus using the same". It has 17 elements with spherical surfaces only. The focal length is
499.265 mm at f/4.06, with a half field of 1.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 226.165 | 11.472 | 1.48749 / 70.23 | element 1 |
| 2 | 1418.036 | 11.054 | air |  |
| 3 | 96.639 | 22.959 | 1.497 / 81.54 | element 2 |
| 4 | -31790.114 | 0.17 | air |  |
| 5 | 3899.372 | 3.401 | 1.83481 / 42.71 | element 3 |
| 6 | 330.026 | 37.415 | air |  |
| 7 | 99.381 | 3.401 | 1.79952 / 42.22 | element 4 |
| 8 | 53.297 | 19.514 | 1.43875 / 94.93 | element 5 |
| 9 | -481.418 | 2.721 | air |  |
| 10 | 194.345 | 10.696 | 1.7552 / 27.51 | element 6 |
| 11 | -115.087 | 3.402 | 1.91082 / 35.25 | element 7 |
| 12 | 221.94 | 3.949 | air |  |
| 13 | -344.287 | 2.551 | 1.7859 / 44.2 | element 8 |
| 14 | 2098.137 | 27.211 | air |  |
| 15 | infinity | 10.204 | air | stop |
| 16 | 481.059 | 3.741 | 1.84666 / 23.78 | element 9 |
| 17 | -212.365 | 0.17 | air |  |
| 18 | -187.876 | 1.531 | 1.80139 / 45.45 | element 10 |
| 19 | 65.157 | 42.631 | air |  |
| 20 | 67.689 | 1.701 | 1.92286 / 18.9 | element 11 |
| 21 | 37.526 | 8.44 | 1.58267 / 46.42 | element 12 |
| 22 | -232.367 | 0.17 | air |  |
| 23 | infinity | 5.102 | air |  |
| 24 | 190.499 | 5.102 | 1.84666 / 23.78 | element 13 |
| 25 | -81.096 | 0.17 | air |  |
| 26 | -88.216 | 1.531 | 1.804 / 46.57 | element 14 |
| 27 | 42.496 | 8.578 | air |  |
| 28 | -64.567 | 1.361 | 1.6968 / 55.53 | element 15 |
| 29 | 131.56 | 5.612 | air |  |
| 30 | 161.565 | 5.77 | 1.72342 / 37.95 | element 16 |
| 31 | -139.595 | 0.17 | air |  |
| 32 | 94.408 | 9.354 | 1.51633 / 64.14 | element 17 |
| 33 | -86.751 | 66.647612 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 499.265 | mm | 2 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 66.633 | mm | 0.267 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 1.3 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
