# Telephoto lens, 18 elements, 293.996 mm, f/4.1

- lens: US9519124B2/example-2
- source: US9519124B2
- example: Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.996
- f_number: 4.1
- half_field_deg: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Olympus Corporation from the patent "Single focal length lens system and image
pickup apparatus using the same". It has 18 elements with spherical surfaces only. The focal length
is 293.996 mm at f/4.1, with a half field of 2.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 191.955 | 5.2 | 1.48749 / 70.23 | element 1 |
| 2 | 917.171 | 8 | air |  |
| 3 | 65.708 | 11.2 | 1.48749 / 70.23 | element 2 |
| 4 | 645.369 | 2 | 1.762 / 40.1 | element 3 |
| 5 | 233.489 | 33.376 | air |  |
| 6 | 68.978 | 2 | 1.8044 / 39.59 | element 4 |
| 7 | 37.317 | 9.4 | 1.43875 / 94.93 | element 5 |
| 8 | 242.015 | 2.323 | air |  |
| 9 | 40.4 | 8.6 | 1.43875 / 94.93 | element 6 |
| 10 | -185.461 | 2 | 1.7725 / 49.6 | element 7 |
| 11 | 49.376 | 7.291 | air |  |
| 12 | infinity | 3 | air | stop |
| 13 | 98.106 | 4 | 1.8081 / 22.76 | element 8 |
| 14 | 1031.019 | 17.758 | air |  |
| 15 | 154.804 | 2.6 | 1.80518 / 25.42 | element 9 |
| 16 | -139.36 | 0.1 | air |  |
| 17 | -139.36 | 1.5 | 1.755 / 52.32 | element 10 |
| 18 | 28.243 | 19.889 | air |  |
| 19 | 30.165 | 1 | 1.84666 / 23.78 | element 11 |
| 20 | 18.508 | 4.9 | 1.53996 / 59.46 | element 12 |
| 21 | -121.485 | 3 | air |  |
| 22 | 198.48 | 3 | 1.84666 / 23.78 | element 13 |
| 23 | -185.101 | 0.1 | air |  |
| 24 | -185.101 | 0.9 | 1.7725 / 49.6 | element 14 |
| 25 | 24.785 | 4.7 | air |  |
| 26 | -35.23 | 0.8 | 1.72916 / 54.68 | element 15 |
| 27 | 527.966 | 4.702 | air |  |
| 28 | 51.272 | 6.2 | 1.6398 / 34.46 | element 16 |
| 29 | -38.027 | 1 | air |  |
| 30 | 123.48 | 7 | 1.53172 / 48.84 | element 17 |
| 31 | -38.505 | 1.5 | 1.85026 / 32.27 | element 18 |
| 32 | -171.204 | 33.413639 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.996 | mm | 1.18 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 33.409 | mm | 0.147 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.2 deg | 11.45 | mm | 0.229 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
