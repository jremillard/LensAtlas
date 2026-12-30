# Camera lens, 6 elements, 10.534 mm, f/1.6406

- lens: US12242135B2/table-3
- source: US12242135B2
- example: Table 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.534
- f_number: 1.6406
- half_field_deg: 29.32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 6
elements and 4 aspheric surfaces. The focal length is 10.534 mm at f/1.64, with a half field of
29.32 degrees.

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
- Half field: 29.325 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.092 | 1 | 1.552 / 75.5 | element 1 |
| 2 | 28.957 | 2.24 | air |  |
| 3 | -8 | 2.8 | 1.778 / 47.2 | element 2, asphere |
| 4 | -12.976 | 3.383 | air | asphere |
| 5 | infinity | 0.03 | air | stop |
| 6 | 12.706 | 2.8 | 1.595 / 68.6 | element 3 |
| 7 | -41.239 | 1.913 | air |  |
| 8 | 10.508 | 2.83 | 1.777 / 49.5 | element 4 |
| 9 | -122.303 | 1.082 | air |  |
| 10 | -23.868 | 1.068 | 1.76 / 25 | element 5 |
| 11 | 8.147 | 0.68 | air |  |
| 12 | 11.511 | 2.8 | 1.777 / 49.5 | element 6, asphere |
| 13 | -64.971 | 2.722 | air | asphere |
| 14 | infinity | 0.4 | 1.519 / 64.2 |  |
| 15 | infinity | 0.55 | air |  |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 5.659 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.09881809 | 7.53568E-04 | 4.31084E-06 | -2.453584E-08 |
| 4 | 0.7777624 | 5.706888E-04 | 3.752684E-06 | 7.155995E-09 |
| 12 | 0.0004252814 | 6.576068E-06 | -4.022184E-09 | 4.084082E-09 |
| 13 | 0.0007288455 | 1.581817E-05 | -1.540529E-07 | 1.929469E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.5342 | mm | 0.0421 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -25.6577 | mm | 0.205 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -35.5687 | mm | 0.285 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.6446 | mm | 0.133 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.5773 | mm | 0.101 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.8783 | mm | 0.063 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12.7962 | mm | 0.102 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 29.325 deg | 5.145 | mm | 0.103 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- Index: the patent calls the index Nd, but 5 of the 6 materials are known glasses or plastics that
  have this index at the e line (546.1 nm), and none fits the d line. For example, 1.519 is the
  glass or plastic with 1.51680 at the d line. So the line named in the patent is probably wrong. It
  is kept here as printed.
