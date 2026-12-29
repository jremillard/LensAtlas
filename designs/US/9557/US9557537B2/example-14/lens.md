# Wide-angle lens, 17 elements, 1 mm, f/2.2

- lens: US9557537B2/example-14
- source: US9557537B2
- example: Example 14, TABLE-US-00040 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.2
- half_field_deg: 49.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens for projection and
projection-type display apparatus". It has 17 elements and 2 aspheric surfaces. The focal length is
1 mm at f/2.2, with a half field of 49.9 degrees.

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
- Half field: 49.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.2886 | 0.6164 | 1.491 / 57.58 | element 1, asphere |
| 2 | -36.9416 | 0.6054 | air | asphere |
| 3 | 5.521 | 0.2641 | 1.744 / 44.78 | element 2 |
| 4 | 2.6427 | 1.6337 | air |  |
| 5 | -8.7302 | 0.2641 | 1.7725 / 49.6 | element 3 |
| 6 | 4.4679 | 1.691 | air |  |
| 7 | 10.4539 | 0.2641 | 1.72342 / 37.95 | element 4 |
| 8 | 4.6142 | 0.6442 | air |  |
| 9 | 5.4558 | 0.5151 | 1.51633 / 64.14 | element 5 |
| 10 | 20.4714 | 2.1462 | air |  |
| 11 | 25.4956 | 0.6872 | 1.59551 / 39.24 | element 6 |
| 12 | -6.9765 | 0.6377 | air |  |
| 13 | 7.726 | 0.5671 | 1.54814 / 45.79 | element 7 |
| 14 | -38.3319 | 0.2463 | air |  |
| 15 | -7.2919 | 0.3166 | 1.62041 / 60.29 | element 8 |
| 16 | 3.0217 | 0.9396 | 1.56732 / 42.82 | element 9 |
| 17 | -21.441 | 3.4956 | air |  |
| 18 | 6.383 | 0.2643 | 1.80518 / 25.42 | element 10 |
| 19 | 3.5042 | 0.6302 | 1.48749 / 70.23 | element 11 |
| 20 | -6.5022 | 0.0748 | air |  |
| 21 | 4.6369 | 0.4052 | 1.48749 / 70.23 | element 12 |
| 22 | 36.9369 | 0.1557 | air |  |
| 23 | -4.4572 | 0.2468 | 1.7725 / 49.6 | element 13 |
| 24 | 2.1165 | 0.0475 | air |  |
| 25 | 2.5243 | 0.6215 | 1.51633 / 64.14 | element 14 |
| 26 | 18.9649 | 0.0176 | air |  |
| 27 | 2.4201 | 0.6762 | 1.48749 / 70.23 | element 15 |
| 28 | -3.4292 | 0.0263 | air |  |
| 29 | 5.5711 | 0.2201 | 1.804 / 46.57 | element 16 |
| 30 | 1.5612 | 0.014 | air |  |
| 31 | 1.6068 | 0.6237 | 1.51633 / 64.14 | element 17 |
| 32 | -8.8139 | 3.7708 | air |  |
| 33 | infinity | 0.2642 | 1.50847 / 61.19 |  |
| 34 | infinity | -0.006849 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.50232E-02 | 2.37275E-02 | -9.80605E-03 | 8.15971E-04 | 1.92159E-04 | -1.53367E-05 | -6.03411E-06 |
| 2 | -3.79783 | 2.98568E-02 | 1.28594E-02 | -2.43828E-03 | -7.75812E-04 | -2.83525E-04 | 8.28747E-05 | 2.29879E-05 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 1 | 2.5023E-07 | 1.2868E-07 | 1.16241E-08 | -3.57199E-09 |
| 2 | 1.20211E-06 | -1.63349E-06 | -1.94059E-07 | 5.94465E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00040 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.946 | mm | 0.0158 | printed | TABLE-US-00040 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
