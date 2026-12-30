# Camera lens, 6 elements, 10.137 mm, f/2

- lens: US12242135B2/table-5
- source: US12242135B2
- example: Table 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.137
- f_number: 2
- half_field_deg: 30.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 6
elements and 6 aspheric surfaces. The focal length is 10.137 mm at f/2, with a half field of 30.06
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
- Half field: 30.06 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.934 | 2.778 | 1.777 / 49.6 | element 1 |
| 2 | 6.96 | 3.74 | air |  |
| 3 | 26.48 | 1 | 1.884 / 41 | element 2, asphere |
| 4 | 5.252 | 5.325 | air | asphere |
| 5 | infinity | 1.111 | air | stop |
| 6 | 7.877 | 2.067 | 1.779 / 36.2 | element 3, asphere |
| 7 | -13.424 | 1.226 | air | asphere |
| 8 | -13.414 | 0.515 | 1.82 / 26.3 | element 4 |
| 9 | 4.445 | 2.658 | 1.782 / 44.7 | element 5 |
| 10 | -25.639 | 1.675 | air |  |
| 11 | -13.412 | 1.306 | 1.595 / 68.6 | element 6, asphere |
| 12 | -7.265 | 2.722 | air | asphere |
| 13 | infinity | 0.4 | 1.519 / 64.2 |  |
| 14 | infinity | 0.55 | air |  |
| 15 | infinity | 0.4 | 1.519 / 64.2 |  |
| 16 | infinity | 4.526 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.00556E-04 | 2.75929E-06 | 0 | 0 |
| 4 | 0 | 2.00965E-04 | -1.34756E-07 | 0 | 0 |
| 6 | 0 | 2.80697E-05 | 2.12179E-06 | 0 | 0 |
| 7 | 0 | 3.86819E-04 | -4.9022E-07 | 0 | 0 |
| 11 | 9.6263 | 4.40961E-04 | 1.30091E-06 | 7.61748E-10 | -8.97563E-08 |
| 12 | 1.1922 | 1.41768E-03 | 2.73979E-05 | -4.20402E-07 | -1.56414E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.1371 | mm | 0.0405 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 50.0785 | mm | 0.401 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.5821 | mm | 0.0607 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.6563 | mm | 0.0533 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.0193 | mm | 0.0322 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.0428 | mm | 0.0403 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 24.6791 | mm | 0.197 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 30.06 deg | 5.145 | mm | 0.103 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- The columns of the two-value rows C and D are not marked in the text; they are read as S11 and
  S12, which is the natural reading but is not certain.
- **Doubtful value** `ih` (calculated 5.34036): ImgH 5.145 is printed for DFOV 60.12, but the real
  chief ray at 30.06 deg lands at about 5.34.
- Index: the patent calls the index Nd, but 3 of the 7 materials are known glasses or plastics that
  have this index at 550 nm, and none fits the d line. For example, 1.519 is the glass or plastic
  with 1.51680 at the d line. So the line named in the patent is probably wrong. It is kept here as
  printed.
