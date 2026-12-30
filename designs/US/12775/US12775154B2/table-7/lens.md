# Wide-angle lens, 8 elements, 6.2284 mm, f/1.62

- lens: US12775154B2/table-7
- source: US12775154B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2284
- f_number: 1.62
- half_field_deg: 50.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.2284 mm at f/1.62, with a half field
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
| 1 | 85.000 | 0.9 | 1.776 / 49.6 | element 1 |
| 2 | 5.185 | 2.99 | air |  |
| 3 | -349.686 | 3 | 1.620 / 25.6 | element 2, Forbes Qcon |
| 4 | -11.325 | 0.404 | air | Forbes Qcon |
| 5 | -5.669 | 3 | 1.539 / 56.0 | element 3, Forbes Qcon |
| 6 | -6.033 | 1.195 | air | Forbes Qcon |
| 7 | infinity | -0.765 | air | stop |
| 8 | 8.285 | 4 | 1.594 / 67.6 | element 4, Forbes Qcon |
| 9 | -8.608 | 0.4 | air | Forbes Qcon |
| 10 | 17.464 | 0.9 | 1.663 / 21.2 | element 5, Forbes Qcon |
| 11 | 4.865 | 1.158 | air | Forbes Qcon |
| 12 | -20.720 | 2.56 | 1.539 / 56.0 | element 6, Forbes Qcon |
| 13 | -7.660 | 0.4 | air | Forbes Qcon |
| 14 | 20.732 | 1.647 | 1.620 / 25.6 | element 7, Forbes Qcon |
| 15 | 7.593 | 0.911 | air | Forbes Qcon |
| 16 | 43.838 | 2.8 | 1.539 / 56.0 | element 8, Forbes Qcon |
| 17 | -10.979 | 0.4 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.519 / 64.2 | filter or cover glass |
| 19 | infinity | 1.773 | air |  |
| 20 | infinity | 0 | air |  |
| 21 | infinity | 1.422 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.846 | -0.4207 | -0.03151 | -0.00117 | 3E-04 |
| 4 | -1.81966 | 4.292 | -0.17001 | 0.00957 | -4.7E-04 | 9.4E-04 |
| 5 | 0 | 4.335 | 1.10214 | 0.0356 | 0.0024 | 0.001 |
| 6 | -1.10673 | 4.491 | 0.37961 | -1.6E-04 | 0.00198 | 6.4E-04 |
| 8 | -4.63484 | 4.35 | 0.11984 | -0.00256 | 0.00187 | 3.1E-04 |
| 9 | 0 | 4.374 | 0.2531 | -0.00147 | 0.00234 | 2.1E-04 |
| 10 | 8.1621 | 4.043 | -0.18315 | -0.00783 | 0.00375 | -0.00125 |
| 11 | 0 | 3.744 | -0.22824 | -0.01899 | -0.00459 | -0.0016 |
| 12 | 0 | 3.819 | 0.92954 | -0.01941 | -0.00525 | -7.1E-04 |
| 13 | 0 | 3.848 | 0.80228 | -0.00712 | 0.00205 | 5.4E-04 |
| 14 | 0 | 3.914 | -0.76393 | 0.03952 | -0.00115 | 0.00114 |
| 15 | -12.0986 | 4.583 | -0.67659 | 0.06135 | -0.00892 | 0.00125 |
| 16 | 0 | 5.284 | 0.73362 | -0.06522 | -9.3E-04 | -6.5E-04 |
| 17 | 0 | 5.353 | 0.60479 | -0.01159 | -0.01139 | -0.00221 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2284 | mm | 0.0249 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.75 deg | 5.145 | mm | 0.026 | printed | Table 21 in text.md |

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
