# Wide-angle lens, 7 elements, 1.91 mm, f/1.85

- lens: US12436368B2/table-13
- source: US12436368B2
- example: Table 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.91
- f_number: 1.85
- half_field_deg: 95
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 7 elements and 12 aspheric surfaces. The focal length is 1.91 mm at f/1.85, with a half field of
95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.103 | 0.8 | 1.776 / 49.6 | element 1 |
| 2 | 3.5 | 2.524 | air |  |
| 3 | -5.638 | 0.8 | 1.539 / 56 | element 2, asphere |
| 4 | 3.7 | 0.692 | air | asphere |
| 5 | 9.891 | 1.542 | 1.816 / 22.8 | element 3, asphere |
| 6 | -32.154 | 0.899 | air | asphere |
| 7 | infinity | 0.15 | air | stop |
| 8 | -43.765 | 1.676 | 1.537 / 56.1 | element 4, asphere |
| 9 | -3 | 0.11 | air | asphere |
| 10 | 4.378 | 1.779 | 1.537 / 56.1 | element 5, asphere |
| 11 | -10.49 | 0.18 | air | asphere |
| 12 | -7.375 | 0.8 | 1.668 / 20.4 | element 6, asphere |
| 13 | 3.913 | 0.13 | air | asphere |
| 14 | 3.935 | 2.166 | 1.539 / 56 | element 7, asphere |
| 15 | -4.837 | 0.6 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.5 / 67 |  |
| 19 | infinity | 0.852 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.733E-02 | -2.402E-03 | 1.96E-04 | -6.09E-06 |
| 4 | 0 | 1.777E-02 | 2.306E-03 | 1.96E-04 | -1.818E-04 |
| 5 | 0 | 1.709E-03 | 2.064E-03 | 1.304E-04 | -2.263E-04 |
| 6 | 0 | 1.129E-02 | 3.172E-03 | -1.08E-03 | 3.442E-05 |
| 8 | 0 | 1.164E-02 | 1.68E-03 | -1.628E-03 | 2.638E-04 |
| 9 | 0 | 2.204E-03 | 1.613E-04 | -9.213E-05 | 0 |
| 10 | 0 | -3.264E-03 | 1.667E-05 | -1.711E-04 | 3.227E-05 |
| 11 | 0 | -1.223E-02 | 7.366E-03 | -2.047E-03 | 1.816E-04 |
| 12 | 0 | -1.057E-02 | 7.528E-03 | -2.078E-03 | 1.521E-04 |
| 13 | 0 | -1.845E-03 | 6.213E-04 | -2.791E-04 | 1.718E-05 |
| 14 | -0.6829 | -1.372E-04 | -6.547E-04 | 9.709E-05 | -7.497E-06 |
| 15 | -9.522 | -2.086E-03 | 8.044E-04 | -8.544E-05 | 3.506E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.91 | mm | 0.00764 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.614 | mm | 0.0529 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.024 | mm | 0.0322 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.425 | mm | 0.0754 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.913 | mm | 0.0473 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.003 | mm | 0.048 | printed | TABLE-US-00013 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.722 | mm | 0.0298 | printed | TABLE-US-00013 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 4.407 | mm | 0.0353 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.752 | mm | 0.011 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Index: the patent does not say for which light it is. 4 of the 7 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
