# Camera lens, 14 elements, 10 mm, f/2.5

- lens: US9541743B2/example-14
- source: US9541743B2
- example: Example 14, TABLE-US-00029 in text.md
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
| 1 | 47.4582 | 2.729 | 1.7725 / 49.6 | element 1 |
| 2 | -147.9167 | 0.317 | air |  |
| 3 | 36.5717 | 1.588 | 1.72916 / 54.68 | element 2 |
| 4 | 14.3687 | 3.792 | air |  |
| 5 | -25.2759 | 0.767 | 1.80518 / 25.42 | element 3 |
| 6 | 26.296 | 4.634 | air |  |
| 7 | -19.9011 | 1.109 | 1.618 / 63.33 | element 4 |
| 8 | -28540.6466 | 2.552 | 1.69895 / 30.13 | element 5 |
| 9 | -19.2799 | 15.743 | air |  |
| 10 | 36.0796 | 2.513 | 1.72047 / 34.71 | element 6 |
| 11 | -37.6616 | 0.4 | air |  |
| 12 | -35.4435 | 0.71 | 1.85026 / 32.27 | element 7 |
| 13 | -99.8243 | 26.866 | air |  |
| 14 | 27.0951 | 1.701 | 1.497 / 81.54 | element 8 |
| 15 | -65.9862 | 0.794 | air |  |
| 16 | infinity | 1.985 | air | stop |
| 17 | -20.8458 | 1.191 | 1.51742 / 52.43 | element 9 |
| 18 | 16.2859 | 0.617 | air |  |
| 19 | 125.004 | 2.863 | 1.48749 / 70.24 | element 10 |
| 20 | -8.0234 | 0.177 | air |  |
| 21 | -7.7914 | 1.195 | 1.788 / 47.37 | element 11 |
| 22 | 32.4539 | 3.924 | 1.497 / 81.54 | element 12 |
| 23 | -16.9401 | 0.39 | air |  |
| 24 | 119.5908 | 4.249 | 1.53715 / 74.81 | element 13 |
| 25 | -14.1508 | 0.475 | air |  |
| 26 | 29.6587 | 2.084 | 1.43875 / 94.94 | element 14 |
| 27 | -77.4035 | 7.156 | air |  |
| 28 | infinity | 27.792 | 1.51633 / 64.14 |  |
| 29 | infinity | 1.191 | 1.50847 / 61.19 |  |
| 30 | infinity | 0.001999 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
