# Wide-angle lens, 8 elements, 6.253 mm, f/1.62

- lens: US12724231B2/table-15
- source: US12724231B2
- example: Table 15, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.253
- f_number: 1.62
- half_field_deg: 50.745
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 13 aspheric surfaces. The focal length is 6.253 mm at f/1.62, with a half field
of 50.745 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Forbes Qcon asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + u⁴ (sum of Q_m Qcon_m(u²)), with u =
  r/r_norm. Qcon_m(x) is the Jacobi polynomial P_m^(0,4)(2x - 1): Qcon_0 = 1, Qcon_1 = 6x - 5 and so
  on.

## System

- Object at infinity.
- Stop: surface 5.
- F-number 1.62 (focal length divided by entrance pupil diameter).
- Half field: 50.745 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -85.0000 | 0.9 | 1.775 / 49.6 | element 1 |
| 2 | 4.9180 | 1.881 | air |  |
| 3 | -612.552 | 3.5 | 1.619 / 25.6 | element 2, Forbes Qcon |
| 4 | -12.0310 | 0.3 | air | Forbes Qcon |
| 5 | infinity | 0.723 | air | stop |
| 6 | -7.8340 | 2.078 | 1.538 / 56.0 | element 3, Forbes Qcon |
| 7 | -6.1610 | 0.6 | air | Forbes Qcon |
| 8 | 16.0070 | 3.29 | 1.742 / 49.1 | element 4, Forbes Qcon |
| 9 | -9.8170 | 0.688 | air | Forbes Qcon |
| 10 | -22.6320 | 1.2 | 1.662 / 21.2 | element 5, Forbes Qcon |
| 11 | 10.6370 | 0.744 | air | Forbes Qcon |
| 12 | 15.0510 | 4 | 1.538 / 56.0 | element 6, Forbes Qcon |
| 13 | -9.3430 | 0.4 | air | Forbes Qcon |
| 14 | -15.4730 | 1.4 | 1.619 / 25.6 | element 7 |
| 15 | 19.4640 | 1.001 | air | Forbes Qcon |
| 16 | 8.7890 | 2.497 | 1.538 / 56.0 | element 8, Forbes Qcon |
| 17 | 37.1760 | 0.278 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.518 / 64.2 | filter or cover glass |
| 19 | infinity | 3.622 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.636 | -0.05249 | 0.00143 | -9.4E-04 | 0 |
| 4 | -7.1605 | 3.623 | 0.1356 | 0.00635 | -0.00159 | 0 |
| 6 | 0 | 3.697 | 0.41265 | -0.00866 | -3.3E-04 | 0 |
| 7 | -0.7828 | 4.199 | 0.13107 | -0.01176 | -4E-04 | 0 |
| 8 | -1.61312 | 4.971 | -0.11399 | 0.01129 | -0.00457 | 0 |
| 9 | 0 | 5.089 | 0.09732 | 0.00947 | -0.00488 | 0 |
| 10 | -62.7115 | 4.764 | -0.18955 | 0.02987 | -0.00737 | 0 |
| 11 | 0 | 4.66 | -0.02428 | 0.05138 | -0.01234 | 0 |
| 12 | 0 | 5.087 | 0.50574 | -0.004 | -0.01918 | 0.0032 |
| 13 | 0 | 5.094 | 0.38086 | -0.08116 | 0.01159 | 0 |
| 15 | -3.22191 | 4.667 | 0.22871 | 0.10687 | -0.01815 | 0 |
| 16 | 0 | 5.37 | -0.33561 | 0.06252 | -0.02992 | 0 |
| 17 | 0 | 5.416 | -0.27734 | -0.0083 | -0.01467 | -0.00506 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.253 | mm | 0.025 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.745 deg | 5.145 | mm | 0.026 | printed | Table 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the letters of an ordinary power series (terms r^4, r^6 and so on), but with
  them no ray comes through. As Forbes Qcon terms, with the printed effective radius of each surface
  as normalization radius, the rays meet at the printed image plane. So the terms are read that way.
  The image height at the edge of the field proves it: it comes out as printed.
- The half field is half of the printed full diagonal field of 101.49 degrees. The full horizontal
  field is 82.5 degrees, the image height 5.145 mm.
