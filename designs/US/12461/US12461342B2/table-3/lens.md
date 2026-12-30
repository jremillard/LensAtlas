# Wide-angle lens, 7 elements, 1.875 mm, f/1.859

- lens: US12461342B2/table-3
- source: US12461342B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.875
- f_number: 1.859
- half_field_deg: 95
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system with
wide field of view". It has 7 elements and 12 aspheric surfaces. The focal length is 1.875 mm at
f/1.86, with a half field of 95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 95 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.458 | 0.8 | 1.776 / 49.6 | element 1 |
| 2 | 4.143 | 1.673 | air |  |
| 3 | 188.86 | 0.8 | 1.623 / 60.3 | element 2, asphere |
| 4 | 3.61 | 1.998 | air | asphere |
| 5 | -4.17 | 1.638 | 1.626 / 25.9 | element 3, asphere |
| 6 | -3 | 0.604 | air | asphere |
| 7 | -4.735 | 1.503 | 1.517 / 67.6 | element 4, asphere |
| 8 | -2.733 | 0.11 | air | asphere |
| 9 | infinity | 0.164 | air | stop |
| 10 | 3.547 | 1.96 | 1.504 / 56.3 | element 5, asphere |
| 11 | -3.3 | 0.194 | air | asphere |
| 12 | -3.191 | 0.8 | 1.816 / 22.8 | element 6, asphere |
| 13 | 5.224 | 0.16 | air | asphere |
| 14 | 3.9 | 2.18 | 1.623 / 60.3 | element 7, asphere |
| 15 | -6.418 | 0.6 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.5 / 67 |  |
| 19 | infinity | 0.516 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.3139E-02 | -4.6403E-04 | -4.2017E-05 | 2.0748E-06 |
| 4 | 0 | 2.2534E-02 | 4.476E-04 | 1.0026E-03 | -2.6068E-04 |
| 5 | 0 | -7.4457E-03 | 8.4544E-04 | -1.015E-05 | 0 |
| 6 | 0 | 1.4067E-02 | 3.154E-04 | 1.101E-05 | 5.8665E-05 |
| 7 | 0 | 1.158E-02 | -4.7383E-03 | 7.753E-04 | -2.8293E-04 |
| 8 | 0 | -4.0971E-03 | 2.6901E-03 | -1.0179E-03 | 1.0317E-04 |
| 10 | 0 | -5.9569E-03 | 4.0665E-03 | -1.1579E-03 | 1.2596E-04 |
| 11 | 0 | -2.4574E-02 | 2.074E-02 | -6.3321E-03 | 7.1799E-04 |
| 12 | 0 | -1.5702E-02 | 1.4283E-02 | -4.6558E-03 | 5.6682E-04 |
| 13 | 0 | 1.5776E-03 | -2.0422E-03 | 7.4109E-04 | -7.0181E-05 |
| 14 | -1.7629 | -5.6379E-03 | 1.1851E-03 | -1.8062E-04 | 1.0284E-05 |
| 15 | -7.3794 | -5.0998E-03 | 3.096E-03 | -5.4106E-04 | 2.6293E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.875 | mm | 0.0075 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.35 | mm | 0.0668 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.917 | mm | 0.0473 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.098 | mm | 0.0888 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.956 | mm | 0.0796 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.752 | mm | 0.03 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.328 | mm | 0.0186 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 4.238 | mm | 0.0339 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.416 | mm | 0.00966 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Index: the patent does not say for which light it is. 4 of the 8 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.504 is the glass
  with 1.50137 at the d line.
