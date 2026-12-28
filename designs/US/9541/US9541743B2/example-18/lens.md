# Camera lens, 15 elements, 10 mm, f/2.5

- lens: US9541743B2/example-18
- source: US9541743B2
- example: Example 18, TABLE-US-00037 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.5
- half_field_deg: 19.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 10 mm at
f/2.5, with a half field of 19.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.0727 | 0.809 | 1.84666 / 23.78 | element 1 |
| 2 | 18.4457 | 3.387 | 1.72047 / 34.71 | element 2 |
| 3 | -80.5449 | 0.062 | air |  |
| 4 | 22.4937 | 1.805 | 1.7725 / 49.6 | element 3 |
| 5 | 254.0232 | 1.24 | air |  |
| 6 | 82.1705 | 0.558 | 1.618 / 63.33 | element 4 |
| 7 | 9.7437 | 2.12 | air |  |
| 8 | -22.3435 | 0.499 | 1.53715 / 74.81 | element 5 |
| 9 | 10.0824 | 1.446 | 1.72047 / 34.71 | element 6 |
| 10 | 33.8623 | 10.447 | air |  |
| 11 | infinity | 1.861 | air | stop |
| 12 | -9.483 | 0.62 | 1.8061 / 40.92 | element 7 |
| 13 | 25.7302 | 0.04 | air |  |
| 14 | 28.3996 | 2.196 | 1.51742 / 52.43 | element 8 |
| 15 | -17.3443 | 3.46 | air |  |
| 16 | 58.8269 | 2.19 | 1.80518 / 25.42 | element 9 |
| 17 | -34.721 | 8.253 | air |  |
| 18 | 15.1705 | 2.951 | 1.53715 / 74.81 | element 10 |
| 19 | -128.7052 | 4.322 | air |  |
| 20 | -77.7489 | 0.623 | 1.8061 / 40.92 | element 11 |
| 21 | 10.817 | 3.074 | 1.497 / 81.54 | element 12 |
| 22 | -18.6816 | 0.062 | air |  |
| 23 | 53.9367 | 1.228 | 1.58913 / 61.14 | element 13 |
| 24 | -56.9792 | 0.75 | air |  |
| 25 | -16.2349 | 0.543 | 1.80518 / 25.42 | element 14 |
| 26 | -28.5157 | 1.319 | air |  |
| 27 | 20.977 | 1.501 | 1.62041 / 60.29 | element 15 |
| 28 | -4723.6871 | 5.593 | air |  |
| 29 | infinity | 21.706 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.93 | 1.50847 / 61.19 |  |
| 31 | infinity | 0.000082 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
