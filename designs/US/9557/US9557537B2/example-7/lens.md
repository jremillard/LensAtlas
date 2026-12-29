# Wide-angle lens, 17 elements, 1 mm, f/2.4

- lens: US9557537B2/example-7
- source: US9557537B2
- example: Example 7, TABLE-US-00019 in text.md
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
| 1 | -6.2003 | 0.6078 | 1.491 / 57.58 | element 1, asphere |
| 2 | -36.423 | 0.5679 | air | asphere |
| 3 | 5.6678 | 0.2604 | 1.744 / 44.78 | element 2 |
| 4 | 2.662 | 1.5298 | air |  |
| 5 | -14.1931 | 0.2605 | 1.7725 / 49.6 | element 3 |
| 6 | 4.5361 | 2.4048 | air |  |
| 7 | 13.2085 | 0.2604 | 1.744 / 44.78 | element 4 |
| 8 | 5.9217 | 0.8188 | air |  |
| 9 | -117.0475 | 0.2902 | 1.72342 / 37.95 | element 5 |
| 10 | -14.3406 | 1.893 | air |  |
| 11 | 7.6008 | 0.6187 | 1.64769 / 33.79 | element 6 |
| 12 | -32.2068 | 0.026 | air |  |
| 13 | 18.2225 | 0.6567 | 1.51633 / 64.14 | element 7 |
| 14 | -7.2155 | 0.2428 | air |  |
| 15 | -6.9134 | 0.217 | 1.618 / 63.33 | element 8 |
| 16 | 2.9627 | 0.9222 | 1.51742 / 52.43 | element 9 |
| 17 | -30.0614 | 3.6277 | air |  |
| 18 | 5.6418 | 0.217 | 1.80518 / 25.42 | element 10 |
| 19 | 3.2615 | 0.6711 | 1.48749 / 70.23 | element 11 |
| 20 | -5.3783 | 0.0407 | air |  |
| 21 | 3.3579 | 0.217 | 1.51742 / 52.43 | element 12 |
| 22 | 7.2873 | 0.3499 | air |  |
| 23 | -3.8692 | 0.2171 | 1.7725 / 49.6 | element 13 |
| 24 | 2.1757 | 0.0712 | air |  |
| 25 | 2.8689 | 0.5032 | 1.64769 / 33.79 | element 14 |
| 26 | 15.5764 | 0.0982 | air |  |
| 27 | 2.4929 | 0.7043 | 1.51633 / 64.14 | element 15 |
| 28 | -3.2526 | 0.026 | air |  |
| 29 | 5.2633 | 0.217 | 1.834 / 37.16 | element 16 |
| 30 | 1.5184 | 0.0131 | air |  |
| 31 | 1.5577 | 0.6171 | 1.48749 / 70.23 | element 17 |
| 32 | -8.6825 | 3.7954 | air |  |
| 33 | infinity | 0.2605 | 1.50847 / 61.19 |  |
| 34 | infinity | -0.008082 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.81618E-02 | 2.23318E-02 | -9.62266E-03 | 7.21296E-04 | 2.29973E-04 | -1.64136E-05 | -5.96855E-06 |
| 2 | -3.79783 | 3.14683E-02 | 1.39977E-02 | -3.58424E-03 | -6.46777E-04 | -2.50305E-04 | 9.89257E-05 | 2.43042E-05 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 1 | 1.78638E-07 | 1.10876E-07 | 6.78425E-09 | -2.10773E-09 |
| 2 | -1.29621E-07 | -1.36897E-06 | -4.38822E-07 | 1.03418E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.968 | mm | 0.0159 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
