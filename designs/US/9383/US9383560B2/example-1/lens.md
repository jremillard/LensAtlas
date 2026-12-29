# Camera lens, 15 elements, 1 mm, f/1.6

- lens: US9383560B2/example-1
- source: US9383560B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 35.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens for projection and projection-type
display apparatus". It has 15 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.6,
with a half field of 35.35 degrees.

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
- Half field: 35.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.9729 | 0.2493 | 1.491 / 57.58 | element 1, asphere |
| 2 | 8.5165 | 0.3283 | air | asphere |
| 3 | 3.8564 | 0.1402 | 1.497 / 81.54 | element 2 |
| 4 | 1.7121 | 1.0055 | air |  |
| 5 | -4.5488 | 0.1194 | 1.71736 / 29.52 | element 3 |
| 6 | 4.4317 | 2.3499 | air |  |
| 7 | -15.9523 | 0.3187 | 1.7859 / 44.2 | element 4 |
| 8 | -4.6473 | 0.2361 | air |  |
| 9 | 4.782 | 0.3245 | 1.804 / 46.57 | element 5 |
| 10 | 29.2817 | 0.8163 | air |  |
| 11 | 3.5604 | 0.3879 | 1.7725 / 49.6 | element 6 |
| 12 | -8.9003 | 0.1039 | 1.497 / 81.54 | element 7 |
| 13 | 5.1578 | 0.5718 | air |  |
| 14 | -9.8089 | 0.0779 | 1.713 / 53.87 | element 8 |
| 15 | 4.2975 | 1.5311 | air |  |
| 16 | 4.0839 | 0.061 | 1.80518 / 25.42 | element 9 |
| 17 | 2.249 | 0.0942 | air |  |
| 18 | 7.3146 | 0.2033 | 1.7859 / 44.2 | element 10 |
| 19 | -3.7179 | 0.1197 | air |  |
| 20 | -1.5994 | 0.0919 | 1.7552 / 27.51 | element 11 |
| 21 | 2.6759 | 0.389 | 1.618 / 63.33 | element 12 |
| 22 | -2.2984 | 0.0208 | air |  |
| 23 | 4.7 | 0.3015 | 1.497 / 81.54 | element 13 |
| 24 | -6.161 | 0.2387 | air |  |
| 25 | -17.3546 | 0.2049 | 1.80518 / 25.42 | element 14 |
| 26 | -5.0225 | 0.0736 | air |  |
| 27 | 9.5064 | 0.3156 | 1.713 / 53.87 | element 15 |
| 28 | -4.5489 | 0.8654 | air |  |
| 29 | infinity | 1.5059 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.00012 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 85.8766 | 1.19164E-02 | -1.49525E-03 | -1.82533E-05 | -4.12637E-04 | 3.53057E-05 | -7.27553E-06 | 1.96616E-06 |
| 2 | -5.64908 | 3.50742E-03 | 2.30167E-04 | -4.43147E-04 | -4.91266E-04 | 7.4921E-05 | -1.83759E-05 | -3.89986E-06 |

| surface | A11 | A12 | A13 | A14 | A15 |
|---|---|---|---|---|---|
| 1 | -2.24256E-06 | 1.78086E-06 | -2.38858E-07 | -1.60083E-07 | -4.12755E-08 |
| 2 | 9.25767E-07 | 3.43131E-07 | -2.71708E-07 | 1.50625E-07 | -4.61108E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.859 | mm | 0.00744 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.35 deg | 0.701 | mm | 0.014 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
