# Wide-angle lens, 7 elements, 1.89 mm, f/1.859

- lens: US12461342B2/table-7
- source: US12461342B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.89
- f_number: 1.859
- half_field_deg: 95
- wavelength_um: 0.5461
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system with
wide field of view". It has 7 elements and 12 aspheric surfaces. The focal length is 1.89 mm at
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
| 1 | 12.578 | 0.845 | 1.776 / 49.6 | element 1 |
| 2 | 3.671 | 1.943 | air |  |
| 3 | -59.77 | 0.857 | 1.623 / 60.3 | element 2, asphere |
| 4 | 4.112 | 1.37 | air | asphere |
| 5 | -5.589 | 1.522 | 1.613 / 26.9 | element 3, asphere |
| 6 | -3.3 | 0.775 | air | asphere |
| 7 | -4.479 | 1.411 | 1.621 / 63.9 | element 4, asphere |
| 8 | -2.934 | 0.115 | air | asphere |
| 9 | infinity | 0.459 | air | stop |
| 10 | 3.706 | 2.003 | 1.503 / 56.4 | element 5, asphere |
| 11 | -3.4 | 0.201 | air | asphere |
| 12 | -3.373 | 0.8 | 1.666 / 20.8 | element 6, asphere |
| 13 | 5.095 | 0.226 | air | asphere |
| 14 | 4.338 | 2.373 | 1.623 / 60.3 | element 7, asphere |
| 15 | -8.984 | 0.6 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.5 / 67 |  |
| 19 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.3992E-02 | -1.1006E-03 | -9.6373E-06 | 2.4511E-06 |
| 4 | 0 | 2.2404E-02 | 9.654E-04 | 5.0835E-05 | -1.1659E-04 |
| 5 | 0 | -2.9662E-03 | 1.8313E-03 | -3.2202E-04 | 0 |
| 6 | 0 | 1.3851E-02 | 3.3025E-04 | -9.0142E-05 | 4.1842E-05 |
| 7 | 0 | 9.6007E-03 | -4.0362E-03 | 5.003E-04 | -1.3487E-04 |
| 8 | 0 | -7.2238E-04 | -7.0245E-05 | -6.7224E-05 | -4.3474E-06 |
| 10 | 0 | -3.4698E-03 | 1.4497E-03 | -3.8434E-04 | 6.2085E-05 |
| 11 | 0 | -1.6692E-02 | 1.3809E-02 | -4.3015E-03 | 5.1751E-04 |
| 12 | 0 | -1.3794E-02 | 1.3642E-02 | -4.7703E-03 | 5.6995E-04 |
| 13 | 0 | -5.8793E-03 | 4.4728E-03 | -7.9598E-04 | 5.2029E-05 |
| 14 | -1.7766 | -1.1092E-02 | 3.3618E-03 | -4.6675E-04 | 2.1634E-05 |
| 15 | -6.7029 | -5.0199E-04 | 1.1036E-03 | -2.2599E-04 | 8.1714E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.89 | mm | 0.00756 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.969 | mm | 0.0558 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.144 | mm | 0.0492 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.493 | mm | 0.0839 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.147 | mm | 0.0812 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.892 | mm | 0.0311 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.936 | mm | 0.0235 | printed | TABLE-US-00007 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 5.04 | mm | 0.0403 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Index: the patent does not say for which light it is. 5 of the 8 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.503 is the glass
  with 1.50137 at the d line.
