# Wide-angle lens, 8 elements, 6.253 mm, f/1.62

- lens: US12724231B2/table-17
- source: US12724231B2
- example: Table 17, TABLE-US-00017 in text.md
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
| 2 | 4.8880 | 1.893 | air |  |
| 3 | -2491.389 | 3.503 | 1.619 / 25.6 | element 2, Forbes Qcon |
| 4 | -12.2410 | 0.3 | air | Forbes Qcon |
| 5 | infinity | 0.731 | air | stop |
| 6 | -7.7550 | 2.017 | 1.538 / 56.0 | element 3, Forbes Qcon |
| 7 | -6.1140 | 0.6 | air | Forbes Qcon |
| 8 | 15.6550 | 3.31 | 1.742 / 49.1 | element 4, Forbes Qcon |
| 9 | -9.9190 | 0.688 | air | Forbes Qcon |
| 10 | -22.4080 | 1.2 | 1.662 / 21.2 | element 5, Forbes Qcon |
| 11 | 10.7690 | 0.718 | air | Forbes Qcon |
| 12 | 14.8660 | 4 | 1.538 / 56.0 | element 6, Forbes Qcon |
| 13 | -9.3680 | 0.4 | air | Forbes Qcon |
| 14 | -15.2310 | 1.4 | 1.619 / 25.6 | element 7 |
| 15 | 18.5820 | 0.981 | air | Forbes Qcon |
| 16 | 8.7750 | 2.562 | 1.538 / 56.0 | element 8, Forbes Qcon |
| 17 | 43.0000 | 0.278 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.518 / 64.2 | filter or cover glass |
| 19 | infinity | 3.621 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.633 | -0.06213 | 0.00178 | -8.7E-04 | 0 |
| 4 | -6.77282 | 3.64 | 0.12999 | 0.00724 | -0.00165 | 0 |
| 6 | 0 | 3.725 | 0.43025 | -0.00823 | -4.3E-04 | 0 |
| 7 | -0.79114 | 4.201 | 0.13495 | -0.01116 | -4.9E-04 | 0 |
| 8 | -1.93566 | 4.988 | -0.12391 | 0.01481 | -0.00476 | 0 |
| 9 | 0 | 5.102 | 0.07774 | 0.01318 | -0.00518 | 0 |
| 10 | -62.7065 | 4.76 | -0.20583 | 0.0282 | -0.00795 | 0 |
| 11 | 0 | 4.676 | -0.03854 | 0.05578 | -0.01523 | 0 |
| 12 | 0 | 5.15 | 0.4778 | 0.01037 | -0.02301 | 0.00386 |
| 13 | 0 | 5.143 | 0.36879 | -0.07474 | 0.01244 | 0 |
| 15 | -4.44831 | 4.698 | 0.23374 | 0.10514 | -0.01891 | 0 |
| 16 | 0 | 5.37 | -0.33171 | 0.05824 | -0.02958 | 0 |
| 17 | 0 | 5.42 | -0.24535 | -0.01286 | -0.01393 | -0.00489 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.253 | mm | 0.025 | printed | TABLE-US-00017 or the text next to it |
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
