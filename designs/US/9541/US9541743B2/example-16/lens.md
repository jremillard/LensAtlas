# Camera lens, 15 elements, 10 mm, f/2.5

- lens: US9541743B2/example-16
- source: US9541743B2
- example: Example 16, TABLE-US-00033 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: 2.5
- half_field_deg: 19.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 10 mm at
f/2.5, with a half field of 19.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.549 | 0.874 | 1.80518 / 25.42 | element 1 |
| 2 | 13.3935 | 3.988 | 1.72047 / 34.71 | element 2 |
| 3 | -34212.0665 | 0.062 | air |  |
| 4 | 21.1772 | 2.08 | 1.7725 / 49.6 | element 3 |
| 5 | 2815.0492 | 1.245 | air |  |
| 6 | 75.0061 | 0.622 | 1.618 / 63.33 | element 4 |
| 7 | 9.5305 | 2.429 | air |  |
| 8 | -24.4663 | 0.625 | 1.618 / 63.33 | element 5 |
| 9 | 9.2585 | 2.237 | 1.738 / 32.26 | element 6 |
| 10 | 36.2329 | 9.186 | air |  |
| 11 | infinity | 1.867 | air | stop |
| 12 | -9.5751 | 0.626 | 1.8061 / 40.92 | element 7 |
| 13 | 18.5396 | 2.597 | 1.51742 / 52.43 | element 8 |
| 14 | -17.727 | 3.486 | air |  |
| 15 | 58.5114 | 2.611 | 1.80518 / 25.42 | element 9 |
| 16 | -33.7601 | 5.936 | air |  |
| 17 | 15.5439 | 3.543 | 1.497 / 81.54 | element 10 |
| 18 | -90.1437 | 4.275 | air |  |
| 19 | -59.6413 | 0.626 | 1.8061 / 40.92 | element 11 |
| 20 | 11.6284 | 3.762 | 1.497 / 81.54 | element 12 |
| 21 | -19.9931 | 0.062 | air |  |
| 22 | 45.3783 | 1.745 | 1.58913 / 61.14 | element 13 |
| 23 | -32.7877 | 0.547 | air |  |
| 24 | -18.2012 | 0.529 | 1.80518 / 25.42 | element 14 |
| 25 | -39.9972 | 0.463 | air |  |
| 26 | 22.1653 | 1.763 | 1.62299 / 58.16 | element 15 |
| 27 | -214748.3648 | 5.616 | air |  |
| 28 | infinity | 21.781 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.933 | 1.50847 / 61.19 |  |
| 30 | infinity | 0.002285 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
