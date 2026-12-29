# Camera lens, 17 elements, 1 mm, f/2.4

- lens: US9557537B2/example-12
- source: US9557537B2
- example: Example 12, TABLE-US-00034 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens for projection and projection-type
display apparatus". It has 17 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.4,
with a half field of 43.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.9772 | 0.4879 | 1.491 / 57.58 | element 1, asphere |
| 2 | -29.238 | 0.4596 | air | asphere |
| 3 | 3.9868 | 0.209 | 1.744 / 44.78 | element 2 |
| 4 | 1.9623 | 1.2658 | air |  |
| 5 | -5.3152 | 0.209 | 1.7725 / 49.6 | element 3 |
| 6 | 13.2288 | 0.3951 | air |  |
| 7 | 16.5895 | 0.2788 | 1.744 / 44.78 | element 4 |
| 8 | 4.1944 | 1.3385 | air |  |
| 9 | 12.5852 | 0.4879 | 1.72342 / 37.95 | element 5 |
| 10 | -7.5713 | 3.634 | air |  |
| 11 | 8.9101 | 0.3535 | 1.7552 / 27.51 | element 6 |
| 12 | 31.9941 | 0.9979 | air |  |
| 13 | 5.2105 | 0.435 | 1.51633 / 64.14 | element 7 |
| 14 | 17.8677 | 0.9595 | air |  |
| 15 | -5.5116 | 0.3485 | 1.65844 / 50.88 | element 8 |
| 16 | 4.1858 | 0.8371 | 1.58913 / 61.14 | element 9 |
| 17 | -5.0642 | 0.0904 | air |  |
| 18 | 6.5651 | 0.1742 | 1.80518 / 25.42 | element 10 |
| 19 | 2.7107 | 0.6723 | 1.48749 / 70.23 | element 11 |
| 20 | -6.4176 | 0.057 | air |  |
| 21 | 3.406 | 0.1758 | 1.7552 / 27.51 | element 12 |
| 22 | 6.0219 | 0.316 | air |  |
| 23 | -3.7602 | 0.1743 | 1.7725 / 49.6 | element 13 |
| 24 | 2.0273 | 0.0504 | air |  |
| 25 | 2.6802 | 0.3832 | 1.64769 / 33.79 | element 14 |
| 26 | 20.6899 | 0.0104 | air |  |
| 27 | 2.0156 | 0.5501 | 1.51633 / 64.14 | element 15 |
| 28 | -3.6246 | 0.0208 | air |  |
| 29 | 5.0353 | 0.1742 | 1.834 / 37.16 | element 16 |
| 30 | 1.4263 | 0.0105 | air |  |
| 31 | 1.4779 | 0.4448 | 1.48749 / 70.23 | element 17 |
| 32 | -6.9697 | 3.1075 | air |  |
| 33 | infinity | 0.2091 | 1.50847 / 61.19 |  |
| 34 | infinity | -0.00795 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 8.88629E-03 | 6.52304E-02 | -2.57746E-02 | 1.67479E-03 | 6.42427E-04 | 6.29479E-05 | -2.86761E-05 |
| 2 | -3.79783 | 1.38954E-02 | 4.53365E-02 | -9.25232E-03 | -9.4857E-04 | -1.43694E-03 | 3.24794E-04 | 1.8424E-04 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 1 | -8.02107E-07 | -1.73363E-06 | 3.51041E-07 | 4.67982E-08 |
| 2 | 3.40995E-05 | -2.13779E-05 | -7.69755E-06 | 2.27537E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00034 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.246 | mm | 0.013 | printed | TABLE-US-00034 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, aspheric
  terms.
- Surface 2 A5 is misprinted as -9.2S232E-03 and read as -9.25232E-03.
