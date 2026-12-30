# Wide-angle lens, 8 elements, 6.249 mm, f/1.62

- lens: US12724231B2/table-13
- source: US12724231B2
- example: Table 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.241
- f_number: 1.62
- half_field_deg: 50.745
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.241 mm at f/1.62, with a half field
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
| 1 | -89.4890 | 0.9 | 1.775 / 49.6 | element 1 |
| 2 | 4.9610 | 1.81 | air |  |
| 3 | 258.123 | 3.516 | 1.619 / 25.6 | element 2, Forbes Qcon |
| 4 | -12.2310 | 0.302 | air | Forbes Qcon |
| 5 | infinity | 0.793 | air | stop |
| 6 | -7.5470 | 1.662 | 1.538 / 56.0 | element 3, Forbes Qcon |
| 7 | -6.4000 | 0.602 | air | Forbes Qcon |
| 8 | 16.6730 | 3.458 | 1.742 / 49.1 | element 4, Forbes Qcon |
| 9 | -9.5000 | 0.688 | air | Forbes Qcon |
| 10 | -16.5230 | 1.2 | 1.662 / 21.2 | element 5, Forbes Qcon |
| 11 | 11.4270 | 0.718 | air | Forbes Qcon |
| 12 | 13.8330 | 3.963 | 1.538 / 56.0 | element 6, Forbes Qcon |
| 13 | -14.2430 | 0.515 | air | Forbes Qcon |
| 14 | 8.9720 | 1.401 | 1.619 / 25.6 | element 7, Forbes Qcon |
| 15 | 4.7890 | 1.005 | air | Forbes Qcon |
| 16 | 7.4020 | 2.69 | 1.538 / 56.0 | element 8, Forbes Qcon |
| 17 | 44.9480 | 0.278 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.518 / 64.2 | filter or cover glass |
| 19 | infinity | 3.601 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.683 | 0.00606 | 0.00348 | -3.9E-04 | 0 |
| 4 | -9.54856 | 3.558 | 0.07364 | -8.8E-04 | -0.00105 | 0 |
| 6 | 0 | 3.541 | 0.31069 | -0.02222 | 3.2E-04 | 0 |
| 7 | -1.02709 | 3.988 | 0.09492 | -0.02639 | 8.4E-04 | 0 |
| 8 | -3.00541 | 4.772 | -0.11605 | 0.00564 | -1.2E-04 | 0 |
| 9 | 0 | 4.956 | 0.05553 | -0.00263 | 0.00206 | 0 |
| 10 | -37.7629 | 4.734 | -0.2367 | -0.01019 | 0.00573 | 0 |
| 11 | 0 | 4.843 | -0.15669 | -0.0083 | -0.00368 | 0 |
| 12 | 0 | 5.203 | 0.40469 | 0.01526 | -0.00879 | 0.00149 |
| 13 | 0 | 5.117 | -0.27029 | 0.079 | -0.00158 | 0 |
| 14 | 0 | 4.741 | -2.01561 | 0.19759 | -0.01031 | 0 |
| 15 | -4.43281 | 4.773 | -0.66858 | 0.21473 | -0.01857 | 0 |
| 16 | 0 | 5.322 | -0.94657 | 0.11668 | -0.04097 | 0 |
| 17 | 0 | 5.427 | -0.38137 | -0.01198 | -0.01837 | -0.00251 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.241 | mm | 0.025 | printed | TABLE-US-00013 or the text next to it |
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
