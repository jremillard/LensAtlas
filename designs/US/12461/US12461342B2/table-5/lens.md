# Wide-angle lens, 7 elements, 1.89 mm, f/1.859

- lens: US12461342B2/table-5
- source: US12461342B2
- example: Table 5, TABLE-US-00005 in text.md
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
| 1 | 13.123 | 0.8 | 1.776 / 49.6 | element 1 |
| 2 | 3.91 | 1.746 | air |  |
| 3 | 388.114 | 0.8 | 1.623 / 60.3 | element 2, asphere |
| 4 | 3.9 | 1.639 | air | asphere |
| 5 | -4.805 | 1.651 | 1.613 / 26.9 | element 3, asphere |
| 6 | -3.3 | 0.743 | air | asphere |
| 7 | -4.88 | 1.439 | 1.53 / 46.3 | element 4, asphere |
| 8 | -2.861 | 0.11 | air | asphere |
| 9 | infinity | 0.272 | air | stop |
| 10 | 3.638 | 2.001 | 1.503 / 56.4 | element 5, asphere |
| 11 | -3.4 | 0.196 | air | asphere |
| 12 | -3.393 | 0.8 | 1.674 / 19.7 | element 6, asphere |
| 13 | 4.894 | 0.272 | air | asphere |
| 14 | 4.13 | 2.432 | 1.623 / 60.3 | element 7, asphere |
| 15 | -9.75 | 0.6 | air | asphere |
| 16 | infinity | 0.4 | 1.519 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.4 | 1.5 / 67 |  |
| 19 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.5092E-02 | -1.2069E-03 | 1.1994E-05 | 9.7747E-07 |
| 4 | 0 | 2.3267E-02 | 9.9777E-04 | -1.1596E-04 | -8.0312E-05 |
| 5 | 0 | -2.7332E-03 | 1.0155E-03 | -1.1108E-04 | 0 |
| 6 | 0 | 1.383E-02 | 1.611E-05 | 1.3238E-04 | 1.1462E-05 |
| 7 | 0 | 1.0028E-02 | -3.9738E-03 | 5.9993E-04 | -1.9428E-04 |
| 8 | 0 | -2.4315E-03 | 1.3333E-03 | -5.1714E-04 | 4.2761E-05 |
| 10 | 0 | -4.7141E-03 | 2.7249E-03 | -7.6289E-04 | 9.7502E-05 |
| 11 | 0 | -2.0003E-02 | 1.7069E-02 | -5.3855E-03 | 6.4342E-04 |
| 12 | 0 | -1.626E-02 | 1.615E-02 | -5.736E-03 | 7.1246E-04 |
| 13 | 0 | -4.4228E-03 | 3.5464E-03 | -6.0947E-04 | 4.3616E-05 |
| 14 | -1.9132 | -9.853E-03 | 2.5914E-03 | -3.2254E-04 | 1.334E-05 |
| 15 | -5.2419 | -1.0965E-03 | 1.061E-03 | -1.9557E-04 | 6.6678E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.89 | mm | 0.00756 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.46 | mm | 0.0597 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.329 | mm | 0.0506 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.13 | mm | 0.097 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.464 | mm | 0.0837 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.861 | mm | 0.0309 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.862 | mm | 0.0229 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 4.992 | mm | 0.0399 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 2.1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Index: the patent does not say for which light it is. 4 of the 8 materials are known glasses and
  plastics that have this index at the e line (546.1 nm), none at the d line: 1.503 is the glass
  with 1.50137 at the d line.
