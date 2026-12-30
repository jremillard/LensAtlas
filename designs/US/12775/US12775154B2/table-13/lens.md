# Wide-angle lens, 8 elements, 6.2525 mm, f/1.6409

- lens: US12775154B2/table-13
- source: US12775154B2
- example: Table 13, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2525
- f_number: 1.6409
- half_field_deg: 50.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.2525 mm at f/1.6409, with a half
field of 50.75 degrees.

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
- F-number 1.6409 (focal length divided by entrance pupil diameter).
- Half field: 50.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -521.923 | 0.9 | 1.776 / 49.6 | element 1 |
| 2 | 5.152 | 2.628 | air |  |
| 3 | -55.198 | 1.916 | 1.663 / 21.2 | element 2, Forbes Qcon |
| 4 | -11.901 | 0.4 | air | Forbes Qcon |
| 5 | infinity | 1.241 | air | stop |
| 6 | 17.216 | 2.537 | 1.714 / 52.7 | element 3, Forbes Qcon |
| 7 | -9.176 | 1.199 | air | Forbes Qcon |
| 8 | -9.016 | 0.9 | 1.646 / 22.8 | element 4, Forbes Qcon |
| 9 | 14.514 | 0.952 | air | Forbes Qcon |
| 10 | 56.694 | 3.009 | 1.537 / 56.0 | element 5, Forbes Qcon |
| 11 | -6.432 | 0.4 | air | Forbes Qcon |
| 12 | 9.711 | 2.176 | 1.537 / 56.0 | element 6, Forbes Qcon |
| 13 | 6.574 | 0.876 | air | Forbes Qcon |
| 14 | 9.391 | 3.486 | 1.537 / 56.0 | element 7, Forbes Qcon |
| 15 | -6.851 | 0.886 | air | Forbes Qcon |
| 16 | -6.390 | 0.9 | 1.648 / 22.6 | element 8, Forbes Qcon |
| 17 | -82.619 | 0.7 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.519 / 64.2 | filter or cover glass |
| 19 | infinity | 2.996 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.507 | -0.12138 | -0.0136 | -0.00134 | -1E-04 |
| 4 | 4.2956 | 3.523 | 0.04328 | -0.01072 | 7E-04 | 0 |
| 6 | 0 | 4.102 | 0.25389 | -0.00954 | 0.00305 | 0 |
| 7 | 0 | 4.168 | 0.22576 | -0.02326 | 0.00468 | 0 |
| 8 | 0 | 4.044 | -0.12061 | -0.02422 | 4.8E-04 | 0 |
| 9 | -36.0935 | 4.545 | 0.15507 | 0.01234 | -0.00683 | 0 |
| 10 | 0 | 5.146 | 0.39615 | 0.02657 | -0.01163 | 0 |
| 11 | -1.91558 | 5.312 | 0.53771 | 0.02073 | 0.00652 | 0 |
| 12 | -2.29741 | 6.065 | -0.29849 | 0.21708 | 0.0078 | 0.01215 |
| 13 | 0 | 5.797 | -3.1591 | 0.41969 | -0.01923 | 0 |
| 14 | 0 | 5.862 | -1.20825 | 0.21453 | 0.04029 | -0.01686 |
| 15 | 0 | 5.682 | 1.58169 | -0.00507 | 0.04434 | 0 |
| 16 | -4.7929 | 5.397 | 0.1074 | -0.03571 | 0 | 0 |
| 17 | 0 | 5.4 | 0.29939 | -0.07028 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2525 | mm | 0.025 | printed | TABLE-US-00013 or the text next to it |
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
