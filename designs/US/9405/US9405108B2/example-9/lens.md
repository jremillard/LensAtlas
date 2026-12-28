# Camera lens, 14 elements, 10 mm, f/2.3

- lens: US9405108B2/example-9
- source: US9405108B2
- example: Example 9, TABLE-US-00018 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.3
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 14 elements with spherical surfaces only. The focal length is 10 mm at
f/2.3, with a half field of 23.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.6537 | 2.354 | 1.51742 / 52.43 | element 1 |
| 2 | 409.7181 | 0.073 | air |  |
| 3 | 24.3742 | 0.837 | 1.618 / 63.33 | element 2 |
| 4 | 11.4347 | 2.343 | air |  |
| 5 | 51.1421 | 0.691 | 1.72342 / 37.95 | element 3 |
| 6 | 21.8063 | 2.201 | air |  |
| 7 | -27.5096 | 1.105 | 1.80518 / 25.42 | element 4 |
| 8 | 44.0155 | 7.873 | air |  |
| 9 | -52.9373 | 1.623 | 1.80518 / 25.42 | element 5 |
| 10 | -21.6979 | 19.566 | air |  |
| 11 | 36.1926 | 1.473 | 1.60562 / 43.7 | element 6 |
| 12 | -91.009 | 12.119 | air |  |
| 13 | infinity | 11.799 | air | stop |
| 14 | 214.2251 | 2.501 | 1.58913 / 61.14 | element 7 |
| 15 | -13.981 | 1.105 | 1.834 / 37.16 | element 8 |
| 16 | -22.2201 | 0.732 | air |  |
| 17 | 21.9256 | 0.978 | 1.48749 / 70.23 | element 9 |
| 18 | 34.1474 | 0.471 | 1.58144 / 40.75 | element 10 |
| 19 | 12.0969 | 1.901 | air |  |
| 20 | -9.349 | 0.839 | 1.804 / 46.58 | element 11 |
| 21 | 20.7715 | 3.334 | 1.497 / 81.54 | element 12 |
| 22 | -14.3296 | 0 | air |  |
| 23 | 56.3479 | 4.692 | 1.497 / 81.54 | element 13 |
| 24 | -13.0569 | 0.438 | air |  |
| 25 | 22.7265 | 2.145 | 1.497 / 81.54 | element 14 |
| 26 | -106.1534 | 6.623 | air |  |
| 27 | infinity | 25.779 | 1.51633 / 64.14 |  |
| 28 | infinity | 1.105 | 1.50847 / 61.19 |  |
| 29 | infinity | 0.002199 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| ih | image height of the chief ray, magnitude | 23.2 deg | 4.2351 | mm | 0.0847 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
