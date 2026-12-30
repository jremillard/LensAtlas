# Wide-angle lens, 7 elements, 1.91 mm, f/1.85

- lens: US12436368B2/table-9
- source: US12436368B2
- example: Table 9, TABLE-US-00009 in text.md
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
| 1 | 11.848 | 0.8 | 1.776 / 49.6 | element 1 |
| 2 | 3.5 | 2.286 | air |  |
| 3 | -7.303 | 0.8 | 1.539 / 56 | element 2, asphere |
| 4 | 3.7 | 0.786 | air | asphere |
| 5 | 15.919 | 1.084 | 1.669 / 20.4 | element 3, asphere |
| 6 | -13.106 | 0.827 | air | asphere |
| 7 | infinity | 0.313 | air | stop |
| 8 | -9.392 | 1.817 | 1.528 / 52.2 | element 4, asphere |
| 9 | -3 | 0.11 | air | asphere |
| 10 | 4.133 | 2.074 | 1.537 / 56.1 | element 5, asphere |
| 11 | -4.804 | 0.18 | air | asphere |
| 12 | -5.251 | 0.8 | 1.668 / 20.4 | element 6, asphere |
| 13 | 4.476 | 0.11 | air | asphere |
| 14 | 4.348 | 2.332 | 1.539 / 56 | element 7, asphere |
| 15 | -5.209 | 0.6 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.5 / 67 |  |
| 19 | infinity | 0.78 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.882E-02 | -2.311E-03 | 1.443E-04 | -3.196E-06 |
| 4 | 0 | 2.307E-02 | 1.675E-03 | 1.124E-03 | -4.025E-04 |
| 5 | 0 | 1.217E-03 | 4.528E-03 | -6.745E-04 | -2.125E-04 |
| 6 | 0 | 1.343E-02 | 3.248E-03 | -1.251E-03 | -1.488E-05 |
| 8 | 0 | 1.477E-02 | -2.914E-03 | 3.216E-04 | -2.271E-04 |
| 9 | 0 | -7.219E-04 | 1.251E-03 | -3.916E-04 | 0 |
| 10 | 0 | -7.446E-03 | 1.807E-03 | -3.336E-04 | 2.8E-05 |
| 11 | 0 | -1.832E-02 | 1.166E-02 | -2.431E-03 | 1.633E-04 |
| 12 | 0 | -1.232E-02 | 8.755E-03 | -2.173E-03 | 1.351E-04 |
| 13 | 0 | 4.881E-03 | -1.696E-03 | 7.696E-05 | -1.52E-06 |
| 14 | -0.5563 | -4.831E-04 | -7.304E-05 | -1.818E-05 | 2.392E-07 |
| 15 | -7.701 | -4.035E-03 | 9.157E-04 | -7.547E-05 | 1.413E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.91 | mm | 0.00764 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.681 | mm | 0.0534 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.443 | mm | 0.0355 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.908 | mm | 0.0873 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.602 | mm | 0.0608 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.502 | mm | 0.036 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.502 | mm | 0.028 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 4.808 | mm | 0.0385 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.68 | mm | 0.0107 | printed | TABLE-US-00009 or the text next to it |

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
