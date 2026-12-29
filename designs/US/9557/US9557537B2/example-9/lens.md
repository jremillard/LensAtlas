# Wide-angle lens, 17 elements, 1 mm, f/2.4

- lens: US9557537B2/example-9
- source: US9557537B2
- example: Example 9, TABLE-US-00025 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 49.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens for projection and
projection-type display apparatus". It has 17 elements and 2 aspheric surfaces. The focal length is
1 mm at f/2.4, with a half field of 49.8 degrees.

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
- Half field: 49.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.2552 | 0.6131 | 1.491 / 57.58 | element 1, asphere |
| 2 | -36.7451 | 0.4379 | air | asphere |
| 3 | 5.3268 | 0.2627 | 1.744 / 44.78 | element 2 |
| 4 | 2.7779 | 1.5187 | air |  |
| 5 | -19.1614 | 0.2686 | 1.7725 / 49.6 | element 3 |
| 6 | 3.6375 | 1.8873 | air |  |
| 7 | 14.5241 | 0.3504 | 1.744 / 44.78 | element 4 |
| 8 | 5.0878 | 0.7703 | air |  |
| 9 | 7.6129 | 0.3812 | 1.51742 / 52.43 | element 5 |
| 10 | 30.7788 | 2.3476 | air |  |
| 11 | 15.925 | 0.6208 | 1.69895 / 30.13 | element 6 |
| 12 | -12.1457 | 0.3454 | air |  |
| 13 | 8.2722 | 0.8465 | 1.51633 / 64.14 | element 7 |
| 14 | -7.2779 | 0.245 | air |  |
| 15 | -6.7722 | 0.2189 | 1.618 / 63.33 | element 8 |
| 16 | 3.0891 | 0.8652 | 1.51742 / 52.43 | element 9 |
| 17 | -240.1098 | 3.203 | air |  |
| 18 | 6.0738 | 0.3504 | 1.80518 / 25.42 | element 10 |
| 19 | 3.3777 | 0.6832 | 1.48749 / 70.23 | element 11 |
| 20 | -5.8123 | 0.0367 | air |  |
| 21 | 3.8371 | 0.2189 | 1.51633 / 64.14 | element 12 |
| 22 | 10.0217 | 0.3464 | air |  |
| 23 | -3.8547 | 0.3067 | 1.7725 / 49.6 | element 13 |
| 24 | 2.1189 | 0.0498 | air |  |
| 25 | 2.5633 | 0.5301 | 1.51633 / 64.14 | element 14 |
| 26 | 22.0419 | 0.0132 | air |  |
| 27 | 2.4721 | 0.7229 | 1.48749 / 70.23 | element 15 |
| 28 | -3.0536 | 0.0262 | air |  |
| 29 | 4.9187 | 0.2189 | 1.7725 / 49.6 | element 16 |
| 30 | 1.5246 | 0.0132 | air |  |
| 31 | 1.5642 | 0.6269 | 1.48749 / 70.23 | element 17 |
| 32 | -8.7591 | 3.7401 | air |  |
| 33 | infinity | 0.2628 | 1.50847 / 61.19 |  |
| 34 | infinity | -0.006388 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.80299E-02 | 2.18574E-02 | -9.28485E-03 | 6.92518E-04 | 2.16638E-04 | -1.57617E-05 | -5.6986E-06 |
| 2 | -3.79783 | 3.08611E-02 | 1.39766E-02 | -3.46566E-03 | -6.29294E-04 | -2.45412E-04 | 9.20796E-05 | 2.25762E-05 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 1 | 1.90289E-07 | 1.05039E-07 | 6.9941E-09 | -2.08566E-09 |
| 2 | -1.63752E-07 | -1.25281E-06 | -3.91652E-07 | 9.3666E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.914 | mm | 0.0157 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
