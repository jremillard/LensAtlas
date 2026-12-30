# Wide-angle lens, 8 elements, 6.2284 mm, f/1.62

- lens: US12775154B2/table-19
- source: US12775154B2
- example: Table 19, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2289
- f_number: 1.62
- half_field_deg: 50.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.2289 mm at f/1.62, with a half field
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
| 1 | -286.450 | 0.9 | 1.776 / 49.6 | element 1 |
| 2 | 5.178 | 2.268 | air |  |
| 3 | 135.744 | 2.955 | 1.620 / 25.6 | element 2, Forbes Qcon |
| 4 | -10.455 | 0.536 | air | Forbes Qcon |
| 5 | -5.288 | 3.012 | 1.539 / 56.0 | element 3, Forbes Qcon |
| 6 | -5.381 | 0.717 | air | Forbes Qcon |
| 7 | infinity | -0.404 | air | stop |
| 8 | 13.516 | 3.491 | 1.746 / 49.2 | element 4, Forbes Qcon |
| 9 | -9.778 | 0.4 | air | Forbes Qcon |
| 10 | -12.878 | 0.9 | 1.663 / 21.2 | element 5, Forbes Qcon |
| 11 | 13.788 | 0.4 | air | Forbes Qcon |
| 12 | -31.919 | 2.739 | 1.539 / 56.0 | element 6, Forbes Qcon |
| 13 | -6.110 | 0.3 | air | Forbes Qcon |
| 14 | 27.782 | 1.087 | 1.620 / 25.6 | element 7, Forbes Qcon |
| 15 | 8.659 | 3.273 | air | Forbes Qcon |
| 16 | 20.682 | 2.486 | 1.539 / 56.0 | element 8, Forbes Qcon |
| 17 | -26.843 | 0.3 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.519 / 64.2 | filter or cover glass |
| 19 | infinity | 3.739 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.88 | -0.30626 | -0.01277 | 5.9E-04 | 3.2E-04 |
| 4 | -0.05582 | 4.151 | -0.28195 | -0.0011 | -0.00444 | 0 |
| 5 | 0 | 4.096 | 0.52907 | 0.00472 | -0.00586 | 4.4E-04 |
| 6 | -1.04123 | 4.466 | 0.35198 | -0.03606 | -0.00271 | 5.9E-04 |
| 8 | -1.86491 | 4.257 | 0.03474 | 0.01136 | 5.1E-04 | 6.2E-04 |
| 9 | 0 | 4.353 | 0.219 | 0.00376 | 0.00433 | 4.6E-04 |
| 10 | -32.0052 | 4.312 | -0.36944 | 0.05103 | -0.00423 | -0.0018 |
| 11 | 0 | 4.498 | -0.33942 | 0.07627 | -0.00857 | -0.00504 |
| 12 | 0 | 4.653 | 1.03726 | -0.09394 | 0.01631 | -0.00601 |
| 13 | 0 | 4.658 | 1.07556 | -0.02227 | 0.01035 | 0 |
| 14 | 0 | 4.49 | -0.69203 | 0.22112 | -0.0487 | 0.00568 |
| 15 | -19.5901 | 4.316 | 0.08881 | 0.1452 | -0.0315 | 0.00298 |
| 16 | 0 | 5.544 | 0.49983 | -0.02595 | -0.00919 | 0 |
| 17 | 0 | 5.556 | 0.34908 | -0.04238 | -0.00853 | -0.00153 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2289 | mm | 0.0249 | printed | TABLE-US-00019 or the text next to it |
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
