# Wide-angle lens, 7 elements, 1.875 mm, f/1.859

- lens: US12461342B2/table-1
- source: US12461342B2
- example: Table 1, TABLE-US-00001 in text.md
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
| 1 | 12.832 | 0.8 | 1.776 / 49.6 | element 1 |
| 2 | 4 | 1.729 | air |  |
| 3 | -38.524 | 0.8 | 1.623 / 60.3 | element 2, asphere |
| 4 | 4.426 | 1.918 | air | asphere |
| 5 | -4.155 | 1.689 | 1.626 / 25.9 | element 3, asphere |
| 6 | -3.009 | 0.53 | air | asphere |
| 7 | -4.727 | 1.493 | 1.511 / 68.1 | element 4, asphere |
| 8 | -2.695 | 0.11 | air | asphere |
| 9 | infinity | 0.245 | air | stop |
| 10 | 3.642 | 1.931 | 1.511 / 55.1 | element 5, asphere |
| 11 | -3.3 | 0.192 | air | asphere |
| 12 | -3.159 | 0.8 | 1.816 / 22.8 | element 6, asphere |
| 13 | 5.134 | 0.152 | air | asphere |
| 14 | 3.903 | 2.163 | 1.623 / 60.3 | element 7, asphere |
| 15 | -6.318 | 0.6 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.5 / 67 |  |
| 19 | infinity | 0.548 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.5267E-02 | -6.8019E-04 | -2.2476E-05 | 1.3313E-06 |
| 4 | 0 | 2.3233E-02 | 8.3037E-04 | 6.4753E-04 | -2.0081E-04 |
| 5 | 0 | -9.8592E-03 | 9.6676E-04 | 1.7915E-05 | 0 |
| 6 | 0 | 1.2897E-02 | 1.1779E-03 | -2.6412E-04 | 1.2287E-04 |
| 7 | 0 | 9.7541E-03 | -3.394E-03 | 3.7675E-04 | -2.218E-04 |
| 8 | 0 | -4.0761E-03 | 2.3874E-03 | -8.9545E-04 | 8.6378E-05 |
| 10 | 0 | -5.0848E-03 | 3.5525E-03 | -1.0607E-03 | 1.1749E-04 |
| 11 | 0 | -2.4222E-02 | 2.0169E-02 | -6.114E-03 | 6.8624E-04 |
| 12 | 0 | -1.6512E-02 | 1.4717E-02 | -4.5133E-03 | 5.1662E-04 |
| 13 | 0 | 1.1937E-03 | -2.139E-03 | 8.2537E-04 | -8.5193E-05 |
| 14 | -1.6497 | -4.1623E-03 | 6.9459E-04 | -1.234E-04 | 8.9833E-06 |
| 15 | -10.193 | -5.3531E-03 | 3.5459E-03 | -6.5628E-04 | 3.5012E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.875 | mm | 0.0075 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.798 | mm | 0.0624 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.327 | mm | 0.0506 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.119 | mm | 0.089 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.827 | mm | 0.0786 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.74 | mm | 0.0299 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.297 | mm | 0.0184 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 4.215 | mm | 0.0337 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.448 | mm | 0.00979 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Index: the patent does not say for which light it is. 4 of the 8 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.519 is the glass
  with 1.51680 at the d line.
