# Camera lens, 14 elements, 10 mm, f/2.5

- lens: US9405108B2/example-8
- source: US9405108B2
- example: Example 8, TABLE-US-00016 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.5
- half_field_deg: 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 14 elements with spherical surfaces only. The focal length is 10 mm at
f/2.5, with a half field of 24.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.0359 | 2.779 | 1.63854 / 55.38 | element 1 |
| 2 | -115.0091 | 0.582 | air |  |
| 3 | 29.1697 | 0.884 | 1.71299 / 53.87 | element 2 |
| 4 | 13.8954 | 3.946 | air |  |
| 5 | -25.7555 | 0.851 | 1.80518 / 25.42 | element 3 |
| 6 | 26.7993 | 6.95 | air |  |
| 7 | -17.9988 | 0.897 | 1.62299 / 58.16 | element 4 |
| 8 | -98.3079 | 2.461 | 1.738 / 32.26 | element 5 |
| 9 | -18.2535 | 11.715 | air |  |
| 10 | 44.0536 | 2.374 | 1.72047 / 34.71 | element 6 |
| 11 | -44.0536 | 0.643 | air |  |
| 12 | -37.9866 | 0.788 | 1.60342 / 38.03 | element 7 |
| 13 | -101.6 | 31.178 | air |  |
| 14 | 40.6142 | 1.795 | 1.497 / 81.54 | element 8 |
| 15 | -44.7319 | 0.794 | air |  |
| 16 | infinity | 1.986 | air | stop |
| 17 | -19.8048 | 1.144 | 1.51742 / 52.43 | element 9 |
| 18 | 16.9153 | 0.589 | air |  |
| 19 | 90.5883 | 3.688 | 1.53715 / 74.81 | element 10 |
| 20 | -8.1797 | 0.02 | air |  |
| 21 | -8.1196 | 1.195 | 1.788 / 47.37 | element 11 |
| 22 | 40.3923 | 3.698 | 1.53715 / 74.81 | element 12 |
| 23 | -20.8848 | 0.207 | air |  |
| 24 | 96.4056 | 4.111 | 1.53715 / 74.81 | element 13 |
| 25 | -15.2648 | 0.475 | air |  |
| 26 | 37.1467 | 1.986 | 1.497 / 81.54 | element 14 |
| 27 | -71.0526 | 7.159 | air |  |
| 28 | infinity | 27.802 | 1.51633 / 64.14 |  |
| 29 | infinity | 1.192 | 1.50847 / 61.19 |  |
| 30 | infinity | 0.001564 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.3 deg | 4.4682 | mm | 0.0894 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
