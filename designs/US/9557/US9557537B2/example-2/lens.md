# Wide-angle lens, 18 elements, 1 mm, f/2.4

- lens: US9557537B2/example-2
- source: US9557537B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 49.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens for projection and
projection-type display apparatus". It has 18 elements and 2 aspheric surfaces. The focal length is
1 mm at f/2.4, with a half field of 49.7 degrees.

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
- Half field: 49.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.2285 | 0.6105 | 1.491 / 57.58 | element 1, asphere |
| 2 | -36.5884 | 0.3341 | air | asphere |
| 3 | 5.8197 | 0.2617 | 1.63854 / 55.38 | element 2 |
| 4 | 2.308 | 1.7186 | air |  |
| 5 | -7.2994 | 0.2616 | 1.7725 / 49.6 | element 3 |
| 6 | 4.692 | 2.3652 | air |  |
| 7 | 22.5769 | 0.2616 | 1.62299 / 58.16 | element 4 |
| 8 | 7.2057 | 0.7494 | air |  |
| 9 | -112.5256 | 0.5236 | 1.51633 / 64.14 | element 5 |
| 10 | -8.8009 | 1.2217 | air |  |
| 11 | 17.9259 | 0.6134 | 1.62588 / 35.7 | element 6 |
| 12 | -9.6007 | 0.0261 | air |  |
| 13 | 8.3609 | 0.5012 | 1.48749 / 70.23 | element 7 |
| 14 | -108.0512 | 0.1934 | air |  |
| 15 | 58.8898 | 0.218 | 1.618 / 63.33 | element 8 |
| 16 | 3.1581 | 0.4063 | air |  |
| 17 | 3.3678 | 0.8047 | 1.51742 / 52.43 | element 9 |
| 18 | -35.3042 | 3.5789 | air |  |
| 19 | 9.8168 | 0.218 | 1.801 / 34.97 | element 10 |
| 20 | 3.4143 | 0.6138 | 1.48749 / 70.23 | element 11 |
| 21 | -5.0181 | 0.186 | air |  |
| 22 | -11.9019 | 0.3201 | 1.51633 / 64.14 | element 12 |
| 23 | -2.0776 | 0.0262 | air |  |
| 24 | -1.9449 | 0.218 | 1.7725 / 49.6 | element 13 |
| 25 | 2.0376 | 0.0262 | air |  |
| 26 | 2.2912 | 0.455 | 1.48749 / 70.23 | element 14 |
| 27 | -8.2452 | 0.0263 | air |  |
| 28 | 2.4063 | 0.6526 | 1.48749 / 70.23 | element 15 |
| 29 | -1.9244 | 0.0261 | air |  |
| 30 | -1.9502 | 0.2186 | 1.62299 / 58.16 | element 16 |
| 31 | -2.6782 | 0.0261 | air |  |
| 32 | 11.4965 | 0.218 | 1.801 / 34.97 | element 17 |
| 33 | 1.6709 | 0.0263 | air |  |
| 34 | 1.7723 | 0.4215 | 1.60342 / 38.03 | element 18 |
| 35 | -8.7356 | 3.9044 | air |  |
| 36 | infinity | 0.2617 | 1.50847 / 61.19 |  |
| 37 | infinity | -0.008594 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.46352E-02 | 2.36638E-02 | -9.2759E-03 | 6.51962E-04 | 2.36779E-04 | -1.90717E-05 | -5.89742E-06 |
| 2 | -3.79783 | 2.93307E-02 | 1.20415E-02 | -2.23278E-03 | -7.70996E-04 | -5.46235E-05 | 1.70744E-05 | 9.17279E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | -4.66676E-09 | 8.20958E-08 | 1.66618E-08 |
| 2 | 6.25753E-07 | 2.44572E-07 | -1.4112E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.078 | mm | 0.0163 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
