# Zoom lens, 9 elements, 5.042 to 48.597 mm, f/2.66 to 6

- lens: US8164674B2/example-2
- source: US8164674B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.042 to 48.597
- f_number: 2.66 to 6
- half_field_deg: 40.35 to 4.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 9 elements and 9 aspheric surfaces. The focal
length is 5.042 to 48.597 mm at f/2.66 to 6, with a half field of 40.35 to 4.43 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.04248 | 2.65542 | 40.35 | 0.3 | 13.5583 | 2.4981 | 3.32887 | 0.38657 |
| 2 | 15.62724 | 4.67023 | 13.48 | 7.09563 | 6.45549 | 13.16957 | 1.02939 | 0.41629 |
| 3 | 48.59655 | 6 | 4.435 | 17.5555 | 0.97647 | 18.98645 | 1.17246 | 0.44186 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.6256 | 3.8459 | 1.7432 / 49.34 | element 1 |
| 2 | -24.3421 | 0.1175 | 1.63387 / 23.38 | element 2, asphere |
| 3 | -160.751 | d3 | air | asphere |
| 4 | 443.0467 | 0.8 | 1.85135 / 40.1 | element 3, asphere |
| 5 | 6.3421 | 2.9963 | air | asphere |
| 6 | -99.7376 | 1.3794 | 1.94595 / 17.98 | element 4 |
| 7 | -13.5019 | 0.7 | 1.7432 / 49.34 | element 5 |
| 8 | 96.0909 | d8 | air | asphere |
| 9 | infinity | 0 | air | stop |
| 10 | 4.7283 | 2.4785 | 1.59201 / 67.02 | element 6, asphere |
| 11 | -24.4763 | 0.101 | air | asphere |
| 12 | 6.6975 | 1.7002 | 1.497 / 81.54 | element 7 |
| 13 | -8.0759 | 0.5676 | 1.62004 / 36.26 | element 8 |
| 14 | 3.3152 | d14 | air |  |
| 15 | 22.6097 | 2.8426 | 1.52542 / 55.78 | element 9, asphere |
| 16 | -14.3688 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 2.7132E-05 | 4.4733E-07 | 1.5703E-11 | 0 | 0 |
| 3 | 0 | 4.9319E-06 | -6.6642E-08 | -3.1944E-10 | 4.7054E-14 | 0 |
| 4 | 0 | -1.3518E-04 | 1.993E-06 | -2.7242E-08 | 1.0017E-10 | -2.687E-13 |
| 5 | 0 | 1.3274E-04 | -1.9445E-06 | 7.4692E-07 | -1.8659E-08 | -2.6362E-10 |
| 8 | 0 | -4.0904E-04 | -1.6552E-06 | -3.2443E-07 | 2.0395E-08 | -4.0672E-10 |
| 10 | 0 | -4.0203E-04 | 8.3604E-05 | -3.0703E-06 | 1.6765E-09 | 6.5791E-08 |
| 11 | 0 | 1.1493E-03 | 1.6702E-04 | 1.615E-07 | -1.7725E-06 | 3.4641E-07 |
| 15 | 2.2323 | 1.1897E-04 | -1.305E-06 | -6.0952E-08 | 0 | 0 |
| 16 | -1.4366 | 4.9634E-04 | -3.0197E-05 | 4.7407E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04248 | mm | 0.0202 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.80897 | mm | 0.0192 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.35 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 15.62724 | mm | 0.0625 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.53923 | mm | 0.0102 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.48 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 48.59655 | mm | 0.194 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.70786 | mm | 0.0243 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.435 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
