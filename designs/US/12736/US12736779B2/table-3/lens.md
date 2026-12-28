# Wide-angle lens, 8 elements, 6.257 mm

- lens: US12736779B2/table-3
- source: US12736779B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.257
- f_number: not given
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.257 mm, with a half field of 50
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -72.492 | 0.8 | 1.7725 / 49.62 | element 1 |
| 2 | 4.854 | 2.567 | air |  |
| 3 | 131.992 | 2.94 | 1.6561 / 21.24 | element 2, asphere |
| 4 | -12.058 | 0.232 | air | asphere |
| 5 | infinity | 1.392 | air | stop |
| 6 | 21.594 | 2.97 | 1.7421 / 49.25 | element 3, asphere |
| 7 | -7.151 | 0.5 | air | asphere |
| 8 | -10.583 | 1 | 1.6561 / 21.24 | element 4, asphere |
| 9 | 23.664 | 0.164 | air | asphere |
| 10 | -35.241 | 3 | 1.5365 / 56.5 | element 5, asphere |
| 11 | -6.418 | 0.1 | air | asphere |
| 12 | 9.073 | 1.621 | 1.6561 / 21.24 | element 6, asphere |
| 13 | 5.055 | 1.005 | air | asphere |
| 14 | 48.774 | 2.82 | 1.5365 / 56.5 | element 7, asphere |
| 15 | -9.085 | 0.449 | air | asphere |
| 16 | 110.243 | 2.923 | 1.5365 / 56.5 | element 8, asphere |
| 17 | 33.53 | 0.8 | air | asphere |
| 18 | infinity | 0.9 | 1.5168 / 64.17 |  |
| 19 | infinity | 2.9 | air |  |
| 20 | infinity | 0.455 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.393E-05 | 8.02E-07 | 1.708E-06 | -5.764E-08 |
| 4 | 0 | -6.786E-05 | 1.848E-05 | 3.087E-07 | -2.529E-08 |
| 6 | 0 | -5.78E-04 | 2.606E-05 | -2.412E-07 | 6.577E-11 |
| 7 | 0 | 1.142E-03 | -5.963E-05 | 2.599E-06 | -3.499E-08 |
| 8 | 0 | 1.046E-03 | -1.363E-04 | 7.514E-06 | -1.974E-07 |
| 9 | 0 | 1.509E-03 | -1.057E-04 | 3.209E-06 | -4.747E-08 |
| 10 | 0 | 4.908E-03 | -2.133E-04 | 5.334E-06 | -4.386E-08 |
| 11 | 0 | 2.708E-03 | -7.157E-05 | 2.351E-06 | -5.909E-09 |
| 12 | 0 | -4.284E-03 | 1.656E-04 | -1.379E-06 | -3.702E-08 |
| 13 | 0 | -6.276E-03 | 2.885E-04 | -1.402E-05 | 6.121E-07 |
| 14 | 0 | 2.674E-03 | -1.955E-04 | 9.093E-06 | -1.632E-07 |
| 15 | 0 | 1.873E-03 | -6.9E-06 | 1.593E-06 | -7.461E-08 |
| 16 | 0 | -7.059E-04 | 6.938E-05 | -1.151E-06 | -2.158E-08 |
| 17 | 0 | -1.594E-03 | 6.121E-05 | -1.553E-06 | 8.457E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2574 | mm | 0.025 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.8627 | mm | 0.0469 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.9772 | mm | 0.136 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.5722 | mm | 0.0606 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.0182 | mm | 0.0881 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.1135 | mm | 0.113 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -20.7074 | mm | 0.166 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 14.522 | mm | 0.116 | printed | TABLE-US-00003 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -91.0254 | mm | 0.728 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
