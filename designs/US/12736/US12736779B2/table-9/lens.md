# Wide-angle lens, 8 elements, 6.262 mm

- lens: US12736779B2/table-9
- source: US12736779B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.262
- f_number: not given
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.262 mm, with a half field of 50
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
| 1 | -88.746 | 0.8 | 1.7725 / 49.62 | element 1 |
| 2 | 4.626 | 2.176 | air |  |
| 3 | -41.048 | 3 | 1.6561 / 21.24 | element 2, asphere |
| 4 | -9.12 | 0.789 | air | asphere |
| 5 | infinity | 1.174 | air | stop |
| 6 | 27.254 | 2.743 | 1.7421 / 49.25 | element 3, asphere |
| 7 | -6.74 | 0.157 | air | asphere |
| 8 | -8.372 | 1 | 1.6142 / 25.6 | element 4, asphere |
| 9 | 26.869 | 0.12 | air | asphere |
| 10 | -105.587 | 3 | 1.5365 / 56.5 | element 5, asphere |
| 11 | -6.533 | 0.1 | air | asphere |
| 12 | 10.294 | 1.679 | 1.6561 / 21.24 | element 6, asphere |
| 13 | 5.391 | 0.259 | air | asphere |
| 14 | 16.791 | 2.443 | 1.5365 / 56.5 | element 7, asphere |
| 15 | 104.738 | 2.36 | air | asphere |
| 16 | 15.15 | 3 | 1.5365 / 56.5 | element 8, asphere |
| 17 | -563.983 | 0.8 | air | asphere |
| 18 | infinity | 0.9 | 1.5168 / 64.17 |  |
| 19 | infinity | 2.9 | air |  |
| 20 | infinity | 0.416 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.251E-04 | 4.627E-06 | -4.455E-07 | 0 |
| 4 | 0 | 3.111E-05 | -1.259E-06 | -4.666E-07 | 0 |
| 6 | 0 | -2.315E-04 | 1.446E-07 | -1.644E-11 | 0 |
| 7 | 0 | 1.404E-03 | -5.362E-05 | 1.061E-06 | 0 |
| 8 | 0 | 1.24E-03 | -6.022E-05 | 2.013E-06 | -7.092E-08 |
| 9 | 0 | 7.535E-04 | -1.944E-06 | -4.65E-07 | 0 |
| 10 | 0 | 3.036E-03 | -6.192E-05 | 4.366E-07 | -1.08E-09 |
| 11 | 0 | 2.533E-03 | -6.025E-05 | 1.086E-06 | 0 |
| 12 | 0 | -2.836E-03 | 6.93E-05 | -5.26E-07 | 0 |
| 13 | 0 | -3.616E-03 | 9.493E-05 | -4.043E-06 | 1.792E-07 |
| 14 | 0 | 3.546E-03 | -1.836E-04 | 7.701E-06 | -1.462E-07 |
| 15 | 0 | 8.907E-04 | 2.752E-05 | 2.259E-06 | -1.092E-07 |
| 16 | 0 | -5.09E-04 | 1.969E-05 | -1.973E-07 | 0 |
| 17 | 0 | -3.169E-04 | 8.522E-07 | -8.011E-08 | 2.13E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2624 | mm | 0.025 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.6705 | mm | 0.0454 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 17.2295 | mm | 0.138 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.5408 | mm | 0.0603 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.2816 | mm | 0.0823 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.8444 | mm | 0.103 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -19.9591 | mm | 0.16 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 36.9146 | mm | 0.295 | printed | TABLE-US-00009 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 27.5497 | mm | 0.22 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
