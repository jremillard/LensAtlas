# Miniature camera lens, 7 elements, 2.702 mm, f/1.2

- lens: US10078199B2/embodiment-5
- source: US10078199B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.702
- f_number: 1.2
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 2.702 mm at
f/1.2, with a half field of 42.5 degrees.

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
- Half field: 42.5004 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.73408454 | 1.547 | 1.565 / 58 | element 1, asphere |
| 2 | 8.464920032 | 2.744 | air | asphere |
| 3 | 23.02512143 | 1.286 | 1.565 / 58 | element 2, asphere |
| 4 | 6.009854895 | 3.252 | air | asphere |
| 5 | 14.65459432 | 22.043 | 1.661 / 20.4 | element 3, asphere |
| 6 | 9.59565139 | 1.158 | air | asphere |
| 7 | infinity | -0.334 | air | stop |
| 8 | 14.89294224 | 5.21 | 1.565 / 58 | element 4, asphere |
| 9 | -7.705173093 | 0.164 | air | asphere |
| 10 | 20.2234431 | 0.88 | 1.565 / 58 | element 5, asphere |
| 11 | 34.80521751 | 0.926 | air | asphere |
| 12 | 6.636103697 | 7.307 | 1.565 / 58 | element 6, asphere |
| 13 | -7.393705694 | 0.05 | air | asphere |
| 14 | -10.87069173 | 2.048 | 1.661 / 20.4 | element 7, asphere |
| 15 | 16.40677615 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.42 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.618955 | 2.411488E-05 | -2.122651E-07 | -2.623113E-09 | 3.299972E-12 |
| 2 | -0.3031024 | -2.768568E-04 | -1.311467E-06 | 4.363415E-08 | -5.902469E-10 |
| 3 | 0.7931451 | 1.946455E-05 | 5.468398E-07 | -4.705487E-09 | 1.243246E-10 |
| 4 | -0.2693259 | 4.26255E-05 | 2.720022E-06 | -1.70758E-08 | -5.1257E-09 |
| 5 | -1.425228 | 3.412442E-05 | 2.402337E-06 | 4.901341E-08 | -1.267717E-09 |
| 6 | 2.770404 | 5.446384E-04 | 2.594212E-05 | 2.621409E-06 | -4.992981E-08 |
| 8 | -2.217054 | -1.334809E-04 | 1.048079E-05 | 1.070173E-06 | 2.190826E-08 |
| 9 | 0.5648879 | -5.69838E-05 | 4.854988E-06 | 7.211801E-08 | -9.066195E-09 |
| 10 | 3.306063 | 1.572129E-04 | 7.454665E-06 | 2.970327E-07 | 9.174876E-09 |
| 11 | 44.53534 | -3.735323E-04 | -1.349042E-05 | -1.793019E-07 | 3.149129E-08 |
| 12 | -0.350385 | -1.732954E-04 | -1.029698E-05 | -4.536958E-07 | -3.42125E-08 |
| 13 | -4.948034 | 2.301144E-03 | -1.793859E-04 | -2.120883E-05 | 1.354472E-06 |
| 14 | 1.72079 | -1.396957E-03 | -2.716891E-05 | 1.91745E-05 | -1.153436E-06 |
| 15 | -48.4048 | -1.932055E-03 | 3.988312E-04 | 1.401473E-05 | 5.815514E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7016 | mm | 0.0108 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -17.95 | mm | 0.144 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.752 | mm | 0.118 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 56.097 | mm | 0.449 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.775 | mm | 0.0782 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 83.348 | mm | 0.667 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.603 | mm | 0.0608 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -9.52 | mm | 0.0762 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `f_element3` (calculated 57.2936), `f_element7` (calculated -9.60481): printed
  focal lengths are computed at the 555 nm reference wavelength; the table's V=20.4 index is a
  d-line value (+0.006 at 555 nm reproduces the print).
