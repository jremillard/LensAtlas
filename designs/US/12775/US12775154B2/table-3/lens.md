# Wide-angle lens, 8 elements, 6.2525 mm, f/1.5464

- lens: US12775154B2/table-3
- source: US12775154B2
- example: Table 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2525
- f_number: 1.5464
- half_field_deg: 50.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.2525 mm at f/1.5464, with a half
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
- Stop: surface 7.
- F-number 1.5464 (focal length divided by entrance pupil diameter).
- Half field: 50.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 221.641 | 0.9 | 1.776 / 49.6 | element 1 |
| 2 | 5.302 | 3.905 | air |  |
| 3 | -11.000 | 2.811 | 1.620 / 25.6 | element 2, Forbes Qcon |
| 4 | -8.300 | 0.6 | air | Forbes Qcon |
| 5 | -21.362 | 1.62 | 1.539 / 56.0 | element 3, Forbes Qcon |
| 6 | -13.000 | 0.11 | air | Forbes Qcon |
| 7 | infinity | 0.11 | air | stop |
| 8 | 10.771 | 3.4 | 1.621 / 63.9 | element 4, Forbes Qcon |
| 9 | -9.000 | 1.319 | air | Forbes Qcon |
| 10 | 22.447 | 0.8 | 1.663 / 21.2 | element 5, Forbes Qcon |
| 11 | 5.557 | 1.661 | air | Forbes Qcon |
| 12 | 40.942 | 2.8 | 1.539 / 56.0 | element 6, Forbes Qcon |
| 13 | -8.640 | 0.532 | air | Forbes Qcon |
| 14 | -101.667 | 0.8 | 1.620 / 25.6 | element 7, Forbes Qcon |
| 15 | 10.053 | 0.5 | air | Forbes Qcon |
| 16 | 10.380 | 2.882 | 1.539 / 56.0 | element 8, Forbes Qcon |
| 17 | -101.818 | 1 | air | Forbes Qcon |
| 18 | infinity | 0.5 | 1.519 / 64.2 | filter or cover glass |
| 19 | infinity | 2.5 | air |  |
| 20 | infinity | 0.5 | 1.519 / 64.2 | filter or cover glass |
| 21 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 4.157 | -0.03967 | 0.02595 | -0.00231 | -0.00109 |
| 4 | -3.2011 | 4.435 | 0.07485 | 0.05017 | -0.00188 | -0.00126 |
| 5 | 0 | 4.647 | 0.0327 | 0.02472 | 0.00216 | -0.00108 |
| 6 | 0.86317 | 4.805 | -0.1913 | 0.01151 | 0.0059 | -0.00131 |
| 8 | -3.60035 | 5.175 | 0.03004 | -0.00787 | 0.00335 | -0.00104 |
| 9 | 0 | 5.194 | 0.29313 | -0.01312 | 0.00488 | -9.6E-04 |
| 10 | -15.8851 | 4.452 | -0.05083 | 0.02787 | -0.01052 | 0.00107 |
| 11 | 0 | 4.026 | -0.12087 | 0.03783 | -0.01245 | -2.6E-04 |
| 12 | 0 | 4.326 | 0.46228 | 0.03257 | -0.00389 | -3.7E-04 |
| 13 | 0 | 4.335 | 0.03645 | -0.03087 | 0.00421 | 3.2E-04 |
| 14 | 0 | 4.106 | -0.88628 | -0.0229 | 0.01332 | 0.00109 |
| 15 | 2.83297 | 4.563 | -0.87748 | 0.00161 | -8.7E-04 | -0.00354 |
| 16 | 0 | 5.243 | -0.05013 | 0.01439 | -0.00314 | 1.4E-04 |
| 17 | 0 | 5.312 | -0.52504 | 0.09749 | -0.00465 | -0.00217 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2525 | mm | 0.025 | printed | TABLE-US-00003 or the text next to it |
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
