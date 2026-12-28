# Wide-angle lens, 6 elements, 5.33 mm, f/1.6

- lens: US11703666B2/table-1
- source: US11703666B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.33
- f_number: 1.6
- half_field_deg: 59.19
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TAMRON CO., LTD. from the patent "Imaging lens and imaging device". It has 6
elements and 4 aspheric surfaces. The focal length is 5.33 mm at f/1.6, with a half field of 59.19
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.19 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.632 | 1 | 1.8478 / 40.12 | element 1, asphere |
| 2 | 3.634 | 2.662 | air | asphere |
| 3 | -14.9 | 4.64 | 1.7521 / 25.05 | element 2 |
| 4 | -9.73 | 0.15 | air |  |
| 5 | infinity | 3.044 | air | stop |
| 6 | 21.297 | 3.22 | 1.5925 / 66.92 | element 3, asphere |
| 7 | -7.662 | 0.15 | air | asphere |
| 8 | 40.75 | 3.04 | 1.603 / 65.46 | element 4 |
| 9 | -8.4 | 0.7 | 1.7618 / 26.61 | element 5 |
| 10 | 15.53 | 0.15 | air |  |
| 11 | 12.05 | 3.14 | 1.618 / 63.41 | element 6 |
| 12 | -36.5 | 1.9 | air |  |
| 13 | infinity | 0.9 | 1.5163 / 64.15 |  |
| 14 | infinity | 5.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.21882 | -2.3791E-03 | 1.0054E-04 | -3.9881E-06 | 7.4205E-08 |
| 2 | -1.0526 | -5.8081E-04 | 2.2769E-04 | -1.3098E-05 | 4.9203E-07 |
| 6 | 0 | -9.2597E-05 | -8.172E-06 | 5.5678E-07 | -1.7474E-08 |
| 7 | 0 | 3.0574E-04 | -5.8183E-06 | 4.9641E-07 | -1.3388E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.3295 | mm | 0.0213 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 59.19 deg | 4.46 | mm | 0.0892 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
