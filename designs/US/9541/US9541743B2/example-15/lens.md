# Camera lens, 15 elements, 10 mm, f/2.5

- lens: US9541743B2/example-15
- source: US9541743B2
- example: Example 15, TABLE-US-00031 in text.md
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
| 1 | -308.9615 | 0.685 | 1.80518 / 25.42 | element 1 |
| 2 | 17.4931 | 3.669 | 1.72047 / 34.71 | element 2 |
| 3 | -55.4171 | 0.062 | air |  |
| 4 | 22.1462 | 1.813 | 1.7725 / 49.6 | element 3 |
| 5 | 196.1507 | 1.24 | air |  |
| 6 | 54.9244 | 0.558 | 1.618 / 63.33 | element 4 |
| 7 | 9.494 | 2.361 | air |  |
| 8 | -18.7868 | 0.499 | 1.48749 / 70.23 | element 5 |
| 9 | 10.5135 | 1.382 | 1.738 / 32.26 | element 6 |
| 10 | 29.6141 | 10.588 | air |  |
| 11 | infinity | 1.861 | air | stop |
| 12 | -10.2665 | 0.465 | 1.7859 / 44.2 | element 7 |
| 13 | 16.9441 | 0.012 | air |  |
| 14 | 17.3787 | 2.343 | 1.51742 / 52.43 | element 8 |
| 15 | -17.3787 | 3.715 | air |  |
| 16 | 46.7497 | 1.159 | 1.80518 / 25.42 | element 9 |
| 17 | -46.7497 | 8.042 | air |  |
| 18 | 16.1146 | 2.693 | 1.497 / 81.54 | element 10 |
| 19 | -135.8991 | 4.532 | air |  |
| 20 | -96.4823 | 0.561 | 1.7859 / 44.2 | element 11 |
| 21 | 11.8321 | 3.138 | 1.497 / 81.54 | element 12 |
| 22 | -16.0758 | 0.091 | air |  |
| 23 | 41.93 | 1.381 | 1.58913 / 61.14 | element 13 |
| 24 | -41.93 | 0.582 | air |  |
| 25 | -17.618 | 0.527 | 1.7552 / 27.51 | element 14 |
| 26 | -66.5989 | 1.973 | air |  |
| 27 | 21.6119 | 1.45 | 1.62299 / 58.16 | element 15 |
| 28 | infinity | 5.595 | air |  |
| 29 | infinity | 21.707 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.93 | 1.50847 / 61.19 |  |
| 31 | infinity | 0.000202 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
