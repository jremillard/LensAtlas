# Wide-angle lens, 8 elements, 6.253 mm, f/1.627

- lens: US12724231B2/table-7
- source: US12724231B2
- example: Table 7, TABLE-US-00007 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.252
- f_number: 1.627
- half_field_deg: 50.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.252 mm at f/1.627, with a half field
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
- F-number 1.627 (focal length divided by entrance pupil diameter).
- Half field: 50.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 128.728 | 0.9 | 1.775 / 49.6 | element 1 |
| 2 | 5.2030 | 2.144 | air |  |
| 3 | -31.4430 | 2.089 | 1.619 / 25.6 | element 2, Forbes Qcon |
| 4 | -9.3090 | 0.444 | air | Forbes Qcon |
| 5 | infinity | 0.971 | air | stop |
| 6 | -6.4780 | 2.046 | 1.538 / 56.0 | element 3, Forbes Qcon |
| 7 | -6.4450 | 0.8 | air | Forbes Qcon |
| 8 | 13.8600 | 3.5 | 1.742 / 49.1 | element 4, Forbes Qcon |
| 9 | -9.9920 | 0.69 | air | Forbes Qcon |
| 10 | -14.2680 | 0.781 | 1.662 / 21.2 | element 5, Forbes Qcon |
| 11 | 9.0280 | 0.72 | air | Forbes Qcon |
| 12 | 11.6180 | 4 | 1.538 / 56.0 | element 6, Forbes Qcon |
| 13 | -9.6090 | 0.4 | air | Forbes Qcon |
| 14 | 6.4860 | 1.267 | 1.619 / 25.6 | element 7, Forbes Qcon |
| 15 | 4.2270 | 1.621 | air | Forbes Qcon |
| 16 | 7.3830 | 2.066 | 1.538 / 56.0 | element 8, Forbes Qcon |
| 17 | 15.8040 | 0.578 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.518 / 64.2 | filter or cover glass |
| 19 | infinity | 3.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.541 | -0.29472 | -0.01143 | -7.3E-04 | 0 |
| 4 | -0.48236 | 3.615 | -0.17735 | -0.00655 | -1.9E-04 | 0 |
| 6 | 0 | 3.178 | 0.08048 | -0.01362 | -2.1E-04 | 0 |
| 7 | -0.59796 | 3.874 | -0.00515 | -0.02574 | 2E-04 | 0 |
| 8 | -4.04617 | 4.794 | -0.20678 | 0.00523 | -2E-05 | 0 |
| 9 | 0 | 5.042 | -0.04461 | -0.00142 | 8.5E-04 | 0 |
| 10 | -30.4033 | 4.834 | -0.33474 | 0.0059 | 0.00574 | 0 |
| 11 | 0 | 5.009 | -0.42278 | 0.01545 | 4.6E-04 | 0 |
| 12 | 0 | 5.451 | -0.09266 | 0.06324 | -4E-05 | 4.9E-04 |
| 13 | 0 | 5.481 | 0.27991 | 0.09288 | 0.00782 | 0 |
| 14 | 0 | 5.315 | -2.13626 | 0.29682 | -0.05863 | 0 |
| 15 | -3.90986 | 4.946 | -0.30731 | 0.25039 | -0.02534 | 0 |
| 16 | 0 | 5.355 | -0.95139 | 0.11858 | -0.03923 | 0 |
| 17 | 0 | 5.391 | -0.59083 | -0.00959 | -0.03595 | -3E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.252 | mm | 0.025 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.75 deg | 5.145 | mm | 0.097 | printed | Table 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints the letters of an ordinary power series (terms r^4, r^6 and so on), but with
  them no ray comes through. As Forbes Qcon terms, with the printed effective radius of each surface
  as normalization radius, the rays meet at the printed image plane. So the terms are read that way.
- The half field is half of the printed full diagonal field of 101.5 degrees. The full horizontal
  field is 82.5 degrees, the image height 5.145 mm.
