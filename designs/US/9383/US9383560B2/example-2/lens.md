# Camera lens, 15 elements, 1 mm, f/1.6

- lens: US9383560B2/example-2
- source: US9383560B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 35.25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens for projection and projection-type
display apparatus". It has 15 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.6,
with a half field of 35.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.7293 | 0.2492 | 1.491 / 57.58 | element 1, asphere |
| 2 | 8.0491 | 0.3683 | air | asphere |
| 3 | 3.5056 | 0.1402 | 1.497 / 81.54 | element 2 |
| 4 | 1.7014 | 1.0231 | air |  |
| 5 | -4.4204 | 0.1194 | 1.71736 / 29.52 | element 3 |
| 6 | 4.1701 | 2.4528 | air |  |
| 7 | -28.546 | 0.3488 | 1.7859 / 44.2 | element 4 |
| 8 | -4.8043 | 0.2458 | air |  |
| 9 | 4.3319 | 0.571 | 1.804 / 46.57 | element 5 |
| 10 | 20.6393 | 0.3561 | air |  |
| 11 | 3.7903 | 0.3926 | 1.7725 / 49.6 | element 6 |
| 12 | -7.7941 | 0.1038 | 1.56384 / 60.67 | element 7 |
| 13 | 5.1239 | 0.681 | air |  |
| 14 | -9.1527 | 0.0778 | 1.713 / 53.87 | element 8 |
| 15 | 4.2137 | 1.5162 | air |  |
| 16 | 3.6919 | 0.0609 | 1.80518 / 25.42 | element 9 |
| 17 | 2.1901 | 0.0886 | air |  |
| 18 | 6.0538 | 0.1876 | 1.7859 / 44.2 | element 10 |
| 19 | -3.7301 | 0.1123 | air |  |
| 20 | -1.628 | 0.0919 | 1.7552 / 27.51 | element 11 |
| 21 | 2.6041 | 0.3733 | 1.618 / 63.33 | element 12 |
| 22 | -2.4241 | 0.2591 | air |  |
| 23 | 6.2392 | 0.3115 | 1.497 / 81.54 | element 13 |
| 24 | -4.0311 | 0.0155 | air |  |
| 25 | 20.403 | 0.1842 | 1.80518 / 25.42 | element 14 |
| 26 | -16.9989 | 0.0755 | air |  |
| 27 | 11.0876 | 0.3075 | 1.713 / 53.87 | element 15 |
| 28 | -4.3545 | 0.8666 | air |  |
| 29 | infinity | 1.5054 | 1.51633 / 64.14 |  |
| 30 | infinity | -0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 78.5057 | 1.2883E-02 | -1.74738E-03 | -1.38027E-04 | -4.41232E-04 | 3.54506E-05 | -5.08269E-06 | 2.4811E-06 |
| 2 | -1.0301301 | 3.3376E-03 | 3.20858E-04 | -3.22425E-04 | -5.09826E-04 | -3.02024E-04 | 1.49182E-04 | -3.7533E-06 |

| surface | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|
| 1 | -2.47203E-06 | 1.4459E-06 | -1.65578E-07 | -1.26581E-07 | -1.92618E-08 |
| 2 | -4.31846E-06 | 4.29205E-07 | -1.67813E-07 | 1.59429E-07 | -5.33404E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.859 | mm | 0.00744 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.25 deg | 0.7008 | mm | 0.014 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
