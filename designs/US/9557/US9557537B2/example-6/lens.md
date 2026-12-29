# Wide-angle lens, 17 elements, 1 mm, f/2.4

- lens: US9557537B2/example-6
- source: US9557537B2
- example: Example 6, TABLE-US-00016 in text.md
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
| 1 | -6.2283 | 0.6104 | 1.491 / 57.58 | element 1, asphere |
| 2 | 75.1107 | 0.1499 | air | asphere |
| 3 | 4.6955 | 0.2615 | 1.63854 / 55.38 | element 2 |
| 4 | 2.4654 | 2.1098 | air |  |
| 5 | -10.4551 | 0.3489 | 1.7725 / 49.6 | element 3 |
| 6 | 5.1666 | 2.2137 | air |  |
| 7 | -421.9807 | 0.2615 | 1.72342 / 37.95 | element 4 |
| 8 | 7.2146 | 0.3489 | air |  |
| 9 | 10.1557 | 0.6103 | 1.51633 / 64.14 | element 5 |
| 10 | -20.9862 | 1.3157 | air |  |
| 11 | 52.4573 | 0.5186 | 1.64769 / 33.79 | element 6 |
| 12 | -10.1439 | 0.0263 | air |  |
| 13 | 7.9654 | 0.5617 | 1.59551 / 39.24 | element 7 |
| 14 | -4329.2449 | 0.6659 | air |  |
| 15 | -74.7123 | 0.218 | 1.618 / 63.33 | element 8 |
| 16 | 3.5683 | 0.4062 | air |  |
| 17 | 3.7977 | 0.9089 | 1.51742 / 52.43 | element 9 |
| 18 | -27.5652 | 4.2384 | air |  |
| 19 | 4.7609 | 0.2944 | 1.801 / 34.97 | element 10 |
| 20 | 2.6057 | 0.633 | 1.48749 / 70.23 | element 11 |
| 21 | -5.9194 | 0.2685 | air |  |
| 22 | -5.3885 | 0.2179 | 1.51633 / 64.14 | element 12 |
| 23 | -3.9866 | 0.2643 | air |  |
| 24 | -2.5201 | 0.218 | 1.7725 / 49.6 | element 13 |
| 25 | 2.4052 | 0.0261 | air |  |
| 26 | 2.5885 | 0.4335 | 1.48749 / 70.23 | element 14 |
| 27 | -4.6984 | 0.0262 | air |  |
| 28 | 2.8264 | 0.7856 | 1.51633 / 64.14 | element 15 |
| 29 | -3.1613 | 0.0261 | air |  |
| 30 | 12.9005 | 0.2179 | 1.804 / 46.57 | element 16 |
| 31 | 1.735 | 0.0262 | air |  |
| 32 | 1.8267 | 0.4172 | 1.618 / 63.33 | element 17 |
| 33 | -8.7195 | 3.8967 | air |  |
| 34 | infinity | 0.2616 | 1.50847 / 61.19 |  |
| 35 | infinity | -0.007905 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 1.60562E-02 | 2.65293E-02 | -9.69716E-03 | 3.77172E-04 | 4.08532E-04 | -5.20217E-05 | -7.382E-06 |
| 2 | -3.79783 | 1.63755E-02 | 2.12177E-02 | -6.64306E-03 | 1.18665E-04 | 6.58843E-05 | -8.53212E-06 | 4.77439E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 8.95192E-07 | 2.27312E-07 | -2.92209E-08 |
| 2 | 1.29257E-08 | -2.30226E-07 | 2.22234E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.07 | mm | 0.0163 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
