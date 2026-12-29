# Wide-angle lens, 17 elements, 1 mm, f/2.4

- lens: US9557537B2/example-5
- source: US9557537B2
- example: Example 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 49.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens for projection and
projection-type display apparatus". It has 17 elements and 2 aspheric surfaces. The focal length is
1 mm at f/2.4, with a half field of 49.6 degrees.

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
- Half field: 49.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.2087 | 0.6086 | 1.491 / 57.58 | element 1, asphere |
| 2 | -36.4724 | 0.8669 | air | asphere |
| 3 | 6.7712 | 0.2607 | 1.744 / 44.78 | element 2 |
| 4 | 2.5167 | 1.4877 | air |  |
| 5 | -11.0026 | 0.2608 | 1.7725 / 49.6 | element 3 |
| 6 | 7.969 | 2.548 | air |  |
| 7 | 53.8672 | 0.2608 | 1.744 / 44.78 | element 4 |
| 8 | 5.6183 | 1.0009 | air |  |
| 9 | -82.4081 | 0.3261 | 1.51742 / 52.43 | element 5 |
| 10 | -10.4968 | 1.3908 | air |  |
| 11 | 10.4154 | 0.5956 | 1.69895 / 30.13 | element 6 |
| 12 | -16.3905 | 0.254 | air |  |
| 13 | 10.1906 | 0.7541 | 1.51633 / 64.14 | element 7 |
| 14 | -6.5577 | 0.2319 | air |  |
| 15 | -6.3269 | 0.2173 | 1.618 / 63.33 | element 8 |
| 16 | 2.8482 | 0.8982 | 1.51742 / 52.43 | element 9 |
| 17 | -29.007 | 3.4233 | air |  |
| 18 | 7.1973 | 0.2173 | 1.80518 / 25.42 | element 10 |
| 19 | 3.9632 | 0.6474 | 1.48749 / 70.23 | element 11 |
| 20 | -5.0606 | 0.0481 | air |  |
| 21 | 3.3043 | 0.2173 | 1.48749 / 70.23 | element 12 |
| 22 | 6.7174 | 0.3775 | air |  |
| 23 | -3.8789 | 0.2174 | 1.7725 / 49.6 | element 13 |
| 24 | 2.1612 | 0.0549 | air |  |
| 25 | 2.6188 | 0.4201 | 1.48749 / 70.23 | element 14 |
| 26 | 45.2489 | 0.013 | air |  |
| 27 | 2.4625 | 0.73 | 1.51633 / 64.14 | element 15 |
| 28 | -3.2804 | 0.026 | air |  |
| 29 | 5.3565 | 0.2173 | 1.804 / 46.57 | element 16 |
| 30 | 1.5329 | 0.0131 | air |  |
| 31 | 1.5732 | 0.607 | 1.48749 / 70.23 | element 17 |
| 32 | -8.6941 | 3.8869 | air |  |
| 33 | infinity | 0.2608 | 1.50847 / 61.19 |  |
| 34 | infinity | -0.008245 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.53891E-02 | 2.36773E-02 | -9.62687E-03 | 6.32895E-04 | 2.39436E-04 | -1.30206E-05 | -6.20677E-06 |
| 2 | -3.79783 | 2.74749E-02 | 1.74702E-02 | -4.60556E-03 | -5.11808E-04 | -2.34153E-04 | 9.97935E-05 | 2.37665E-05 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 1 | 8.06777E-08 | 1.01798E-07 | 3.6012E-09 | -9.15384E-10 |
| 2 | -8.85441E-07 | -1.37785E-06 | -4.34891E-07 | 1.11337E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.06 | mm | 0.0162 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
