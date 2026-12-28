# Wide-angle lens, 8 elements, 6.257 mm

- lens: US12736779B2/table-1
- source: US12736779B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.257
- f_number: not given
- half_field_deg: 50.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.257 mm, with a half field of 50.75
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
- Half field: 50.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -95.599 | 0.8 | 1.7725 / 49.62 | element 1 |
| 2 | 4.676 | 2.453 | air |  |
| 3 | 850.431 | 3 | 1.6561 / 21.24 | element 2, asphere |
| 4 | -11.314 | 0.375 | air | asphere |
| 5 | infinity | 1.224 | air | stop |
| 6 | 18.989 | 3 | 1.7421 / 49.25 | element 3, asphere |
| 7 | -7.543 | 0.5 | air | asphere |
| 8 | -11.521 | 1 | 1.6561 / 21.24 | element 4, asphere |
| 9 | 16.079 | 0.108 | air | asphere |
| 10 | 96.844 | 2.999 | 1.5365 / 56.5 | element 5, asphere |
| 11 | -7.07 | 0.118 | air | asphere |
| 12 | 8.648 | 1.503 | 1.6561 / 21.24 | element 6, asphere |
| 13 | 5.004 | 1.244 | air | asphere |
| 14 | 68.109 | 2.808 | 1.5365 / 56.5 | element 7, asphere |
| 15 | -9.68 | 0.146 | air | asphere |
| 16 | 48.466 | 2.845 | 1.5365 / 56.5 | element 8, asphere |
| 17 | 28.696 | 0.8 | air | asphere |
| 18 | infinity | 0.9 | 1.5168 / 64.17 |  |
| 19 | infinity | 2.9 | air |  |
| 20 | infinity | 0.457 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 6.283E-06 | 1.349E-07 | 1.263E-06 | -2.811E-08 |
| 4 | 0 | 1.699E-05 | 1.385E-06 | 8.377E-07 | -4.042E-08 |
| 6 | 0 | -3.639E-04 | 1.608E-05 | -1.15E-07 | -2.348E-10 |
| 7 | 0 | 1.105E-03 | -5.131E-05 | 1.93E-06 | -2.183E-08 |
| 8 | 0 | 5.591E-04 | -5.521E-05 | 3.333E-06 | -9.631E-08 |
| 9 | 0 | 7.228E-04 | -2.778E-05 | 7.318E-07 | -2.661E-08 |
| 10 | 0 | 4.097E-03 | -1.301E-04 | 1.891E-06 | -3.473E-09 |
| 11 | 0 | 2.731E-03 | -3.056E-05 | -1.123E-06 | 5.68E-08 |
| 12 | 0 | -3.618E-03 | 1.34E-04 | -2.777E-06 | 4.384E-08 |
| 13 | 0 | -5.556E-03 | 1.971E-04 | -6.892E-06 | 2.328E-07 |
| 14 | 0 | 2.406E-03 | -1.586E-04 | 6.277E-06 | -1.231E-07 |
| 15 | 0 | 1.823E-03 | 4.749E-05 | -4.3E-06 | 6.348E-08 |
| 16 | 0 | -7.404E-04 | 1.056E-04 | -5.764E-06 | 1.008E-07 |
| 17 | 0 | -1.862E-03 | 7.12E-05 | -2.61E-06 | 3.519E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2571 | mm | 0.025 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.7508 | mm | 0.046 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 17.0414 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.6428 | mm | 0.0611 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.0851 | mm | 0.0807 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.4064 | mm | 0.0993 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -21.6356 | mm | 0.173 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 15.9993 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -138.0612 | mm | 1.1 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
