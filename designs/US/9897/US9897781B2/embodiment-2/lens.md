# Wide-angle lens, 7 elements, 3.414 mm, f/1.2

- lens: US9897781B2/embodiment-2
- source: US9897781B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.414
- f_number: 1.2
- half_field_deg: 100
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 12 aspheric surfaces. The focal length is 3.414 mm at
f/1.2, with a half field of 100 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 100 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.9002006 | 2.232 | 1.702 / 41.15 | element 1 |
| 2 | 11.21619303 | 8.412 | air |  |
| 3 | -19.78663237 | 2.839 | 1.565 / 58 | element 2, asphere |
| 4 | 7.24880106 | 3.004 | air | asphere |
| 5 | 20.58356249 | 18.449 | 1.632 / 23.4 | element 3, asphere |
| 6 | -12.69617188 | 0 | air | asphere |
| 7 | infinity | 1.294 | air | stop |
| 8 | 13.39049993 | 4.704 | 1.565 / 58 | element 4, asphere |
| 9 | -13.5170821 | 0.376 | air | asphere |
| 10 | -15.81362596 | 1.768 | 1.65 / 21.4 | element 5, asphere |
| 11 | 6.9135128 | 0.13 | air | asphere |
| 12 | 7.867846724 | 3.179 | 1.565 / 58 | element 6, asphere |
| 13 | 86.46043888 | 3.749 | air | asphere |
| 14 | 6.85134818 | 8.02 | 1.565 / 58 | element 7, asphere |
| 15 | 201.0326562 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.308 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 1.933912 | 1.123483E-04 | -1.392673E-07 | 4.513229E-09 | 4.335088E-11 | -1.069253E-12 | 5.654648E-15 |
| 4 | -0.3858963 | -4.53738E-04 | 1.29477E-06 | 2.016883E-08 | 7.336173E-11 | -7.304525E-13 | 1.238495E-14 |
| 5 | 5.117383 | -2.862699E-04 | -2.372119E-07 | -5.74918E-09 | 4.06336E-10 | 1.667472E-12 | -1.040735E-14 |
| 6 | -2.299742 | -8.991623E-06 | 4.848725E-07 | 1.321003E-08 | -4.402492E-10 | 8.930301E-12 | 4.560165E-14 |
| 8 | -0.5136786 | -2.950156E-05 | 1.869698E-07 | 3.858575E-08 | -1.409052E-09 | -8.644341E-14 | -7.625573E-16 |
| 9 | -0.5964997 | -4.07381E-05 | -1.026079E-06 | -1.470663E-08 | 4.60102E-10 | -3.732226E-12 | 2.832806E-17 |
| 10 | 0.07753137 | 7.616772E-05 | -3.993908E-06 | 3.248841E-09 | 1.510128E-09 | 5.332691E-12 | -2.680473E-16 |
| 11 | -1.284751 | -1.285736E-05 | -8.637112E-07 | -3.422349E-08 | 9.468955E-10 | -1.738647E-13 | -4.04463E-16 |
| 12 | -0.4972141 | -3.91594E-05 | -1.059939E-06 | 5.383333E-10 | -2.410515E-10 | 2.232937E-11 | 8.699824E-15 |
| 13 | 44.98599 | -1.890737E-04 | 6.280048E-06 | 2.09154E-08 | 4.578987E-10 | 1.180854E-11 | 2.085329E-15 |
| 14 | -0.20729 | -4.956466E-04 | -7.386762E-07 | 3.831124E-09 | -2.872008E-09 | -2.016393E-12 | 2.534808E-14 |
| 15 | -50 | 9.709E-04 | -3.3504E-05 | -9.535927E-07 | 2.999885E-08 | -2.592937E-17 | -1.081916E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.4139 | mm | 0.0137 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -20.777 | mm | 0.166 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.018 | mm | 0.0721 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.721 | mm | 0.126 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.67 | mm | 0.101 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.12 | mm | 0.057 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 15.051 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 12.33 | mm | 0.0986 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -7.18063): patent's element focal length is at the 555
  nm reference; the printed index 1.65 is the d-line value.
