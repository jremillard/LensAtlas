# Wide-angle lens, 8 elements, 6.2297 mm, f/1.62

- lens: US12775154B2/table-17
- source: US12775154B2
- example: Table 17, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2297
- f_number: 1.62
- half_field_deg: 50.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.2297 mm at f/1.62, with a half field
of 50.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Forbes Qcon asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + u⁴ (sum of Q_m Qcon_m(u²)), with u =
  r/r_norm. Qcon_m(x) is the Jacobi polynomial P_m^(0,4)(2x - 1): Qcon_0 = 1, Qcon_1 = 6x - 5 and so
  on.

## System

- Object at infinity.
- Stop: surface 7.
- F-number 1.62 (focal length divided by entrance pupil diameter).
- Half field: 50.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.119 | 0.9 | 1.776 / 49.6 | element 1 |
| 2 | 4.570 | 2.621 | air |  |
| 3 | -296.484 | 2.288 | 1.620 / 25.6 | element 2, Forbes Qcon |
| 4 | -6.208 | 0.212 | air | Forbes Qcon |
| 5 | -4.905 | 2.77 | 1.539 / 56.0 | element 3, Forbes Qcon |
| 6 | -6.500 | 0.711 | air | Forbes Qcon |
| 7 | infinity | -0.342 | air | stop |
| 8 | 12.260 | 4.02 | 1.591 / 61.3 | element 4, Forbes Qcon |
| 9 | -6.266 | 0.12 | air | Forbes Qcon |
| 10 | -20.954 | 0.951 | 1.663 / 21.2 | element 5, Forbes Qcon |
| 11 | 7.928 | 0.774 | air | Forbes Qcon |
| 12 | -11.810 | 2.151 | 1.539 / 56.0 | element 6, Forbes Qcon |
| 13 | -6.023 | 0.12 | air | Forbes Qcon |
| 14 | 8.878 | 2.292 | 1.620 / 25.6 | element 7, Forbes Qcon |
| 15 | 5.977 | 2.302 | air | Forbes Qcon |
| 16 | 11.645 | 2.81 | 1.539 / 56.0 | element 8, Forbes Qcon |
| 17 | -71.277 | 1.7 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.519 / 64.2 | filter or cover glass |
| 19 | infinity | 2.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.702 | -0.46901 | -0.06717 | -0.00971 | -0.00112 |
| 4 | 0 | 4.066 | -0.05388 | -0.04254 | -0.00514 | 2.6E-04 |
| 5 | 0 | 4.056 | 1.08875 | 0.04505 | 0.01009 | 0.00115 |
| 6 | -1.1052 | 4.218 | 0.33465 | -0.01202 | 0.00267 | -1.6E-04 |
| 8 | -4.77761 | 4.178 | -0.00968 | -3.1E-04 | 4E-05 | 4E-05 |
| 9 | 0 | 4.419 | 0.44132 | -0.00513 | 0.00391 | 6E-05 |
| 10 | 0 | 4.295 | -0.26041 | 0.04329 | -0.00327 | 0 |
| 11 | 0 | 4.401 | -0.62495 | 0.06549 | -0.01391 | 8.9E-04 |
| 12 | 0 | 4.49 | 1.30591 | -0.08512 | 0 | 0 |
| 13 | 0 | 4.485 | 1.1781 | -0.04298 | 0 | 0 |
| 14 | 0 | 4.32 | -0.76934 | -0.00367 | -0.00995 | 0 |
| 15 | -7.03355 | 4.484 | -0.14334 | 0.03254 | -0.00796 | 0.00119 |
| 16 | 0 | 5.557 | 0.09257 | 0.0242 | -0.01063 | 0 |
| 17 | 0 | 5.552 | 0.06185 | -0.00881 | -0.00388 | -0.0014 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2297 | mm | 0.0249 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.75 deg | 5.145 | mm | 0.026 | printed | Table 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the letters of an ordinary power series (terms r^4, r^6 and so on), but with
  them no ray comes through. As Forbes Qcon terms, with the printed effective radius of each surface
  as normalization radius, the rays meet at the printed image plane. So the terms are read that way.
  The image height at the edge of the field proves it: it comes out as printed.
- The half field is half of the printed full diagonal field of 101.5 degrees. The full horizontal
  field is 82.5 degrees, the image height 5.1450 mm.
