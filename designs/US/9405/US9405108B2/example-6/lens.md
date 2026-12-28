# Camera lens, 15 elements, 10 mm, f/2.5

- lens: US9405108B2/example-6
- source: US9405108B2
- example: Example 6, TABLE-US-00012 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.5
- half_field_deg: 28.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 10 mm at
f/2.5, with a half field of 28.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.0884 | 3.237 | 1.70154 / 41.24 | element 1 |
| 2 | 384.8019 | 0.097 | air |  |
| 3 | 35.9455 | 1.015 | 1.63854 / 55.38 | element 2 |
| 4 | 17.3466 | 3.76 | air |  |
| 5 | 108.3901 | 0.894 | 1.62041 / 60.29 | element 3 |
| 6 | 21.7691 | 4.354 | air |  |
| 7 | -31.7646 | 0.774 | 1.58913 / 61.14 | element 4 |
| 8 | 60.9474 | 10.981 | air |  |
| 9 | -96.9782 | 0.827 | 1.84661 / 23.78 | element 5 |
| 10 | 24.732 | 5.402 | 1.738 / 32.26 | element 6 |
| 11 | -36.3082 | 15.359 | air |  |
| 12 | 34.6544 | 2.666 | 1.7495 / 35.28 | element 7 |
| 13 | -217.1542 | 7.002 | air |  |
| 14 | 25.6579 | 0.725 | 1.48749 / 70.23 | element 8 |
| 15 | 15.0992 | 21.494 | air |  |
| 16 | infinity | 7.614 | air | stop |
| 17 | 111.3602 | 3.449 | 1.497 / 81.54 | element 9 |
| 18 | -24.7471 | 0.972 | air |  |
| 19 | -21.5612 | 0.532 | 1.72916 / 54.68 | element 10 |
| 20 | 27.6715 | 0.429 | air |  |
| 21 | 63.9589 | 3.097 | 1.48749 / 70.23 | element 11 |
| 22 | -13.5757 | 0.29 | air |  |
| 23 | -11.9088 | 0.633 | 1.788 / 47.37 | element 12 |
| 24 | 50.0219 | 3.319 | 1.53715 / 74.81 | element 13 |
| 25 | -19.6002 | 0.484 | air |  |
| 26 | 121.8129 | 4.03 | 1.53715 / 74.81 | element 14 |
| 27 | -17.3652 | 0.25 | air |  |
| 28 | 39.9649 | 2.651 | 1.497 / 81.54 | element 15 |
| 29 | -64.6217 | 8.716 | air |  |
| 30 | infinity | 33.841 | 1.51633 / 64.14 |  |
| 31 | infinity | 1.45 | 1.50847 / 61.19 |  |
| 32 | infinity | 0.00415 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 28.9 deg | 5.4387 | mm | 0.109 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
