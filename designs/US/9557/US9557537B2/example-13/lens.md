# Wide-angle lens, 17 elements, 1 mm, f/2.4

- lens: US9557537B2/example-13
- source: US9557537B2
- example: Example 13, TABLE-US-00037 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 49.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens for projection and
projection-type display apparatus". It has 17 elements and 2 aspheric surfaces. The focal length is
1 mm at f/2.4, with a half field of 49.9 degrees.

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
| 1 | -6.2945 | 0.617 | 1.491 / 57.58 | element 1, asphere |
| 2 | -36.9762 | 0.4407 | air | asphere |
| 3 | 5.5617 | 0.2645 | 1.744 / 44.78 | element 2 |
| 4 | 2.6583 | 1.6528 | air |  |
| 5 | -8.6232 | 0.2643 | 1.7725 / 49.6 | element 3 |
| 6 | 4.4749 | 1.6249 | air |  |
| 7 | 11.0059 | 0.3514 | 1.72342 / 37.95 | element 4 |
| 8 | 4.6046 | 0.6376 | air |  |
| 9 | 5.4714 | 0.5242 | 1.51823 / 58.9 | element 5 |
| 10 | 23.9645 | 1.943 | air |  |
| 11 | 26.2442 | 0.6169 | 1.59551 / 39.24 | element 6 |
| 12 | -7.4143 | 1.3524 | air |  |
| 13 | 7.5453 | 0.5202 | 1.56732 / 42.82 | element 7 |
| 14 | -45.7149 | 0.2465 | air |  |
| 15 | -7.1415 | 0.2756 | 1.62041 / 60.29 | element 8 |
| 16 | 3.0009 | 0.9779 | 1.56732 / 42.82 | element 9 |
| 17 | -16.4634 | 3.2221 | air |  |
| 18 | 6.2262 | 0.221 | 1.80518 / 25.42 | element 10 |
| 19 | 3.4352 | 0.6273 | 1.48749 / 70.23 | element 11 |
| 20 | -6.49 | 0.0748 | air |  |
| 21 | 4.5489 | 0.408 | 1.48749 / 70.23 | element 12 |
| 22 | 23.5065 | 0.1685 | air |  |
| 23 | -4.4255 | 0.2217 | 1.7725 / 49.6 | element 13 |
| 24 | 2.1217 | 0.0459 | air |  |
| 25 | 2.5152 | 0.615 | 1.51633 / 64.14 | element 14 |
| 26 | 19.3927 | 0.0177 | air |  |
| 27 | 2.4331 | 0.6805 | 1.48749 / 70.23 | element 15 |
| 28 | -3.4247 | 0.0264 | air |  |
| 29 | 5.4413 | 0.2203 | 1.804 / 46.57 | element 16 |
| 30 | 1.5579 | 0.0133 | air |  |
| 31 | 1.6008 | 0.6231 | 1.51633 / 64.14 | element 17 |
| 32 | -8.8143 | 3.7748 | air |  |
| 33 | infinity | 0.2644 | 1.50847 / 61.19 |  |
| 34 | infinity | -0.006999 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.61886E-02 | 2.35097E-02 | -9.7892E-03 | 8.0998E-04 | 1.94939E-04 | -1.56162E-05 | -5.93326E-06 |
| 2 | -3.79783 | 3.0868E-02 | 1.26733E-02 | -2.53609E-03 | -7.90044E-04 | -2.85301E-04 | 8.42156E-05 | 2.33884E-05 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 1 | 2.68336E-07 | 1.36726E-07 | 5.09739E-10 | -1.82143E-09 |
| 2 | 1.29574E-06 | -1.53123E-06 | -2.80046E-07 | 7.2078E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00037 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 3.95 | mm | 0.0158 | printed | TABLE-US-00037 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
