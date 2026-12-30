# Wide-angle lens, 7 elements, 1.908 mm, f/1.85

- lens: US12436368B2/table-11
- source: US12436368B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.908
- f_number: 1.85
- half_field_deg: 95
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 7 elements and 12 aspheric surfaces. The focal length is 1.908 mm at f/1.85, with a half field
of 95 degrees.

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
| 1 | 11.15 | 0.8 | 1.776 / 49.6 | element 1 |
| 2 | 3.5 | 2.46 | air |  |
| 3 | -5.844 | 0.8 | 1.539 / 56 | element 2, asphere |
| 4 | 3.7 | 0.732 | air | asphere |
| 5 | 11.597 | 1.172 | 1.669 / 20.4 | element 3, asphere |
| 6 | -28.998 | 0.868 | air | asphere |
| 7 | infinity | 0.171 | air | stop |
| 8 | -30.86 | 1.749 | 1.516 / 54.1 | element 4, asphere |
| 9 | -3 | 0.11 | air | asphere |
| 10 | 4.252 | 1.834 | 1.537 / 56.1 | element 5, asphere |
| 11 | -11.322 | 0.18 | air | asphere |
| 12 | -9.779 | 0.8 | 1.668 / 20.4 | element 6, asphere |
| 13 | 3.814 | 0.13 | air | asphere |
| 14 | 3.787 | 2.304 | 1.539 / 56 | element 7, asphere |
| 15 | -4.913 | 0.6 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.5 / 67 |  |
| 19 | infinity | 0.991 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.021E-02 | -2.859E-03 | 2.156E-04 | -6.115E-06 |
| 4 | 0 | 2.226E-02 | 3.111E-03 | 1.727E-04 | -2.586E-04 |
| 5 | 0 | 4.73E-04 | 3.959E-03 | -2.932E-04 | -2.641E-04 |
| 6 | 0 | 1.256E-02 | 3.401E-03 | -9.005E-04 | -4.356E-05 |
| 8 | 0 | 1.14E-02 | 6.206E-04 | -1.003E-03 | 1.386E-04 |
| 9 | 0 | -3.904E-04 | 9.917E-04 | -2.298E-04 | 0 |
| 10 | 0 | -5.89E-03 | 1.229E-03 | -2.715E-04 | 2.505E-05 |
| 11 | 0 | -1.914E-02 | 1.176E-02 | -2.667E-03 | 1.958E-04 |
| 12 | 0 | -1.232E-02 | 8.895E-03 | -2.3E-03 | 1.615E-04 |
| 13 | 0 | 5.101E-03 | -2.769E-03 | 2.819E-04 | -1.558E-05 |
| 14 | -0.7631 | 1.203E-03 | -1.505E-03 | 2.413E-04 | -1.578E-05 |
| 15 | -7.579 | -3.327E-03 | 8.488E-04 | -5.874E-05 | 3.846E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.908 | mm | 0.00763 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.889 | mm | 0.0551 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.083 | mm | 0.0327 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.528 | mm | 0.1 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.305 | mm | 0.0504 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.003 | mm | 0.048 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.013 | mm | 0.0321 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 4.373 | mm | 0.035 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.891 | mm | 0.0116 | printed | TABLE-US-00011 or the text next to it |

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
