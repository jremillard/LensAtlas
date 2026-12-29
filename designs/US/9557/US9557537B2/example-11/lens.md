# Camera lens, 17 elements, 1 mm, f/2.4

- lens: US9557537B2/example-11
- source: US9557537B2
- example: Example 11, TABLE-US-00031 in text.md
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
| 1 | -4.9795 | 0.4881 | 1.491 / 57.58 | element 1, asphere |
| 2 | -29.2515 | 0.4808 | air | asphere |
| 3 | 3.76 | 0.2092 | 1.744 / 44.78 | element 2 |
| 4 | 1.9711 | 1.262 | air |  |
| 5 | -5.4913 | 0.2773 | 1.7725 / 49.6 | element 3 |
| 6 | 5.0789 | 0.4645 | air |  |
| 7 | 6.6073 | 0.277 | 1.744 / 44.78 | element 4 |
| 8 | 4.2087 | 1.1869 | air |  |
| 9 | 11.3905 | 0.4882 | 1.72342 / 37.95 | element 5 |
| 10 | -7.7356 | 3.6248 | air |  |
| 11 | 9.5979 | 0.3474 | 1.7552 / 27.51 | element 6 |
| 12 | 36.4568 | 1.122 | air |  |
| 13 | 5.1914 | 0.434 | 1.51633 / 64.14 | element 7 |
| 14 | 17.0654 | 0.8683 | air |  |
| 15 | -7.1412 | 0.3487 | 1.65844 / 50.88 | element 8 |
| 16 | 3.7422 | 0.8375 | 1.58913 / 61.14 | element 9 |
| 17 | -6.1503 | 0.0915 | air |  |
| 18 | 6.5879 | 0.1743 | 1.80518 / 25.42 | element 10 |
| 19 | 2.7405 | 0.6847 | 1.48749 / 70.23 | element 11 |
| 20 | -6.0402 | 0.0471 | air |  |
| 21 | 3.4078 | 0.1742 | 1.7552 / 27.51 | element 12 |
| 22 | 6.1265 | 0.31 | air |  |
| 23 | -3.5731 | 0.1743 | 1.7725 / 49.6 | element 13 |
| 24 | 2.0411 | 0.048 | air |  |
| 25 | 2.6656 | 0.3818 | 1.64769 / 33.79 | element 14 |
| 26 | 14.6048 | 0.0104 | air |  |
| 27 | 2.0865 | 0.5465 | 1.51633 / 64.14 | element 15 |
| 28 | -3.4214 | 0.0209 | air |  |
| 29 | 4.7282 | 0.1743 | 1.834 / 37.16 | element 16 |
| 30 | 1.463 | 0.0105 | air |  |
| 31 | 1.5184 | 0.4373 | 1.48749 / 70.23 | element 17 |
| 32 | -6.9731 | 3.1243 | air |  |
| 33 | infinity | 0.2092 | 1.50847 / 61.19 |  |
| 34 | infinity | -0.008459 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 1.07921E-02 | 6.11282E-02 | -2.44055E-02 | 1.66534E-03 | 5.80072E-04 | 4.78867E-05 | -2.43595E-05 |
| 2 | -3.79783 | 1.5201E-02 | 4.20044E-02 | -9.34597E-03 | -5.94563E-04 | -1.267E-03 | 2.43053E-04 | 1.40379E-04 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 1 | -2.47283E-07 | -2.18507E-06 | 6.93448E-07 | -2.27566E-08 |
| 2 | 3.39685E-05 | -1.54884E-05 | -4.72097E-06 | 1.19544E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00031 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.263 | mm | 0.0131 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
