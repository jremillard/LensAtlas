# Camera lens, 12 elements, 84.853 mm, f/1.85

- lens: US12831104B2/example-2
- source: US12831104B2
- example: Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 84.853
- f_number: 1.85
- half_field_deg: 14
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system". It has 12 elements with spherical surfaces only. The focal length
is 84.853 mm at f/1.85, with a half field of 14 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.001 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.5903 | 6.716 | 1.8081 / 22.76 | element 1 |
| 2 | 250 | 4.134 | air |  |
| 3 | 54.4191 | 3.242 | 1.7725 / 49.6 | element 2 |
| 4 | 87.8376 | 0.1 | air |  |
| 5 | 42.6165 | 6.392 | 1.456 / 91.37 | element 3 |
| 6 | -1029.0613 | 1.2 | 2.0007 / 25.46 | element 4 |
| 7 | 30.7264 | 7.02 | air |  |
| 8 | 33.1538 | 7.106 | 1.4978 / 82.57 | element 5 |
| 9 | 2847.8763 | 2.046 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 1361.3846 | 1.2 | 1.553 / 55.07 | element 6 |
| 12 | 35.8243 | 11.802 | air |  |
| 13 | 105.7816 | 1.2 | 1.8052 / 25.46 | element 7 |
| 14 | 30.0129 | 5.549 | 1.7292 / 54.67 | element 8 |
| 15 | 177.6261 | 7.465 | air |  |
| 16 | 70 | 6.745 | 2.0007 / 25.46 | element 9 |
| 17 | -91.9564 | 6.374 | air |  |
| 18 | 135.9285 | 1.2 | 1.673 / 38.26 | element 10 |
| 19 | 50.2105 | 7.839 | air |  |
| 20 | 85.3901 | 2.439 | 2.001 / 29.13 | element 11 |
| 21 | 157.8735 | 6.189 | air |  |
| 22 | -36.1082 | 4.843 | 1.8081 / 22.76 | element 12 |
| 23 | -200 | 9.15 | air |  |
| 24 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 25 | infinity | 0.999942 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 84.853 | mm | 0.339 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.001 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
