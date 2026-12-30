# Wide-angle lens, 8 elements, 6.2289 mm, f/1.62

- lens: US12775154B2/table-9
- source: US12775154B2
- example: Table 9, TABLE-US-00009 in text.md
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
| 1 | 85.000 | 0.9 | 1.776 / 49.6 | element 1 |
| 2 | 5.458 | 3.295 | air |  |
| 3 | -52.791 | 2.8 | 1.620 / 25.6 | element 2, Forbes Qcon |
| 4 | -9.255 | 2.003 | air | Forbes Qcon |
| 5 | -5.750 | 2.8 | 1.539 / 56.0 | element 3, Forbes Qcon |
| 6 | -5.320 | 0.223 | air | Forbes Qcon |
| 7 | infinity | 0 | air | stop |
| 8 | 7.831 | 4 | 1.594 / 67.6 | element 4, Forbes Qcon |
| 9 | -8.682 | 0.11 | air | Forbes Qcon |
| 10 | 22.129 | 0.862 | 1.663 / 21.2 | element 5, Forbes Qcon |
| 11 | 4.493 | 0.941 | air | Forbes Qcon |
| 12 | -35.814 | 2.8 | 1.539 / 56.0 | element 6, Forbes Qcon |
| 13 | -8.888 | 0.18 | air | Forbes Qcon |
| 14 | 16.151 | 2.196 | 1.620 / 25.6 | element 7, Forbes Qcon |
| 15 | 7.374 | 2.11 | air | Forbes Qcon |
| 16 | 57.124 | 2.8 | 1.539 / 56.0 | element 8, Forbes Qcon |
| 17 | -14.786 | 0.11 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.519 / 64.2 | filter or cover glass |
| 19 | infinity | 0.15 | air |  |
| 20 | infinity | 0 | air |  |
| 21 | infinity | 0.821 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 4.149 | -0.37648 | -0.02794 | -0.00353 | -4E-05 |
| 4 | -1.77234 | 4.491 | -0.19256 | -0.02268 | -0.00111 | 7.5E-04 |
| 5 | 0 | 4.309 | 0.96326 | -0.01444 | 0.0081 | 5.7E-04 |
| 6 | -1.19166 | 4.425 | 0.38518 | -0.01766 | 0.00313 | 4.1E-04 |
| 8 | -4.82149 | 4.383 | 0.13277 | -0.01292 | 4.9E-04 | -2E-05 |
| 9 | 0 | 4.328 | 0.25309 | -0.01622 | 0.00179 | -3E-04 |
| 10 | 22.6034 | 4.105 | -0.25868 | -0.01964 | 0.00782 | -0.00417 |
| 11 | 0 | 3.775 | -0.38618 | -0.03317 | -0.00515 | -0.00179 |
| 12 | 0 | 3.86 | 1.10935 | -0.04078 | -0.01212 | 0.00211 |
| 13 | 0 | 3.795 | 1.26929 | -0.04559 | 0.0029 | -0.00308 |
| 14 | 0 | 3.898 | -0.02554 | -0.05209 | -1.5E-04 | -0.00198 |
| 15 | -14.1813 | 4.587 | -0.25444 | -0.0709 | -0.01427 | 0.00216 |
| 16 | 0 | 5.603 | 1.04786 | 0.15077 | -0.01809 | 0.01407 |
| 17 | 0 | 5.331 | 0.46071 | 0.22792 | 0.00764 | 0.00648 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2297 | mm | 0.0249 | printed | TABLE-US-00009 or the text next to it |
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
