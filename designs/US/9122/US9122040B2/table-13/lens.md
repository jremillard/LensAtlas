# Wide-angle lens, 13 elements, 4.28 mm, f/1.4

- lens: US9122040B2/table-13
- source: US9122040B2
- example: Table 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.28
- f_number: 1.4
- half_field_deg: 50.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by RICOH IMAGING COMPANY, LTD. from the patent "Superwide-angle lens system". It
has 13 elements and 4 aspheric surfaces. The focal length is 4.28 mm at f/1.4, with a half field of
50.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.556 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 20.899 | 0.2 | air |  |
| 3 | 28.869 | 1.854 | 1.6935 / 53.2 | element 2, asphere |
| 4 | 14.454 | 5.882 | air | asphere |
| 5 | 27.128 | 1.3 | 1.83481 / 42.7 | element 3 |
| 6 | 10.531 | 2.521 | air |  |
| 7 | 19.785 | 3.239 | 1.84666 / 23.8 | element 4 |
| 8 | -299.469 | 1 | 1.497 / 81.6 | element 5 |
| 9 | 8.028 | 6.399 | air |  |
| 10 | -11.451 | 1.2 | 1.84666 / 23.8 | element 6 |
| 11 | -16.384 | 0 | air |  |
| 12 | -60.15 | 2.183 | 1.8042 / 46.5 | element 7 |
| 13 | -20.674 | 0.1 | air |  |
| 14 | 12.066 | 3.858 | 1.5168 / 64.2 | element 8 |
| 15 | -31.02 | 1.5 | air |  |
| 16 | infinity | 5.442 | air | stop |
| 17 | -8.631 | 0.8 | 1.69895 / 30 | element 9 |
| 18 | 45.655 | 2.624 | 1.497 / 81.6 | element 10 |
| 19 | -10.592 | 0.257 | air |  |
| 20 | 11.267 | 3.17 | 1.85135 / 40.1 | element 11, asphere |
| 21 | -28.069 | 0.8 | air | asphere |
| 22 | 46.443 | 0.8 | 1.90366 / 31.3 | element 12 |
| 23 | 6.967 | 4.006 | 1.48749 / 70.4 | element 13 |
| 24 | -18.808 | 3.5 | air |  |
| 25 | infinity | 1.05 | 1.51633 / 64.1 |  |
| 26 | infinity | 2.390227 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.855E-04 | -1.162E-06 | 5.208E-09 | -1.299E-11 |
| 4 | 0 | 1.524E-04 | -1.336E-06 | 4.855E-10 | -2.753E-12 |
| 20 | 0 | -4.937E-05 | 2.03E-06 | -3.32E-08 | 2.404E-09 |
| 21 | 0 | 2.683E-04 | 1.13E-06 | -5.403E-08 | 3.903E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.28 | mm | 0.0171 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 2.39 | mm | 0.00956 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.8 deg | 5 | mm | 0.1 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
