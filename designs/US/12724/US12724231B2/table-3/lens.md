# Wide-angle lens, 8 elements, 6.241 mm, f/1.62

- lens: US12724231B2/table-3
- source: US12724231B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.252
- f_number: 1.62
- half_field_deg: 50.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.252 mm at f/1.62, with a half field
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
- Stop: surface 5.
- F-number 1.62 (focal length divided by entrance pupil diameter).
- Half field: 50.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -632.799 | 0.9 | 1.776 / 49.6 | element 1 |
| 2 | 5.0421 | 2.615 | air |  |
| 3 | -53.8049 | 1.742 | 1.620 / 25.6 | element 2, Forbes Qcon |
| 4 | -9.1925 | 0.4 | air | Forbes Qcon |
| 5 | infinity | 1.385 | air | stop |
| 6 | -5.2796 | 1.537 | 1.539 / 56.0 | element 3, Forbes Qcon |
| 7 | -5.3810 | 1.034 | air | Forbes Qcon |
| 8 | 13.1756 | 3.586 | 1.743 / 49.1 | element 4, Forbes Qcon |
| 9 | -8.2350 | 0.4 | air | Forbes Qcon |
| 10 | -7.6370 | 0.9 | 1.663 / 21.2 | element 5, Forbes Qcon |
| 11 | 53.9939 | 0.4 | air | Forbes Qcon |
| 12 | 115.417 | 3 | 1.539 / 56.0 | element 6, Forbes Qcon |
| 13 | -7.6419 | 0.4 | air | Forbes Qcon |
| 14 | 10.9693 | 1.517 | 1.620 / 25.6 | element 7, Forbes Qcon |
| 15 | 5.9356 | 2.2 | air | Forbes Qcon |
| 16 | 66.9373 | 2.212 | 1.539 / 56.0 | element 8, Forbes Qcon |
| 17 | -21.1103 | 0.7 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.519 / 64.2 | filter or cover glass |
| 19 | infinity | 3.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.419 | -0.5083 | -0.04352 | -0.00464 | -3.5E-04 |
| 4 | 0.64509 | 3.699 | -0.33871 | -0.01822 | -0.00141 | 0 |
| 6 | 0 | 3.672 | 0.83951 | 0.02426 | 0.00192 | 0 |
| 7 | -1.51671 | 3.973 | 0.47577 | 0.03341 | 0.0047 | 7E-04 |
| 8 | -7.91099 | 5.049 | 0.12836 | 0.02978 | 9.9E-04 | 0 |
| 9 | 0 | 5.077 | 0.31122 | 0.02644 | 0.00243 | 0 |
| 10 | -7.2213 | 4.945 | -0.35292 | 0.06097 | -0.00676 | 0 |
| 11 | 0 | 4.991 | 0.08552 | 0.05727 | -0.01385 | 0 |
| 12 | 0 | 5.191 | 0.77534 | 0.00501 | 0.00266 | 0 |
| 13 | 0 | 5.106 | 0.78755 | 0.05245 | 0.01592 | 0 |
| 14 | 0 | 4.923 | -1.0847 | 0.1808 | -0.03016 | -3.4E-04 |
| 15 | -6.24729 | 4.779 | -0.05876 | 0.09208 | -0.02933 | 0 |
| 16 | 0 | 5.003 | 0.03223 | -0.00219 | -0.02831 | 0 |
| 17 | 0 | 5.21 | -0.0063 | -0.0288 | -0.02469 | 3.4E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.252 | mm | 0.025 | printed | TABLE-US-00003 or the text next to it |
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
  field is 82.5 degrees, the image height 5.145 mm.
