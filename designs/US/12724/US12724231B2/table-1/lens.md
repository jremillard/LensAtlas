# Wide-angle lens, 8 elements, 6.232 mm, f/1.62

- lens: US12724231B2/table-1
- source: US12724231B2
- example: Table 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.232
- f_number: 1.62
- half_field_deg: 50.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.232 mm at f/1.62, with a half field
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
| 1 | 300.236 | 0.9 | 1.773 / 49.6 | element 1 |
| 2 | 4.8153 | 2.237 | air |  |
| 3 | -925.249 | 2.366 | 1.614 / 25.6 | element 2, Forbes Qcon |
| 4 | -10.4928 | 0.4 | air | Forbes Qcon |
| 5 | infinity | 0.997 | air | stop |
| 6 | -5.0423 | 1.44 | 1.537 / 56.0 | element 3, Forbes Qcon |
| 7 | -4.8469 | 0.8 | air | Forbes Qcon |
| 8 | 14.1033 | 4 | 1.739 / 49.1 | element 4, Forbes Qcon |
| 9 | -8.7207 | 0.4 | air | Forbes Qcon |
| 10 | -6.6565 | 0.9 | 1.656 / 21.2 | element 5, Forbes Qcon |
| 11 | 124.594 | 0.4 | air | Forbes Qcon |
| 12 | 20.3077 | 3.015 | 1.537 / 56.0 | element 6, Forbes Qcon |
| 13 | -13.7704 | 0.4 | air | Forbes Qcon |
| 14 | 8.3385 | 1.343 | 1.614 / 25.6 | element 7, Forbes Qcon |
| 15 | 5.1532 | 1.749 | air | Forbes Qcon |
| 16 | 8.9394 | 2.677 | 1.537 / 56.0 | element 8, Forbes Qcon |
| 17 | 73.4341 | 0.7 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.519 / 64.2 | filter or cover glass |
| 19 | infinity | 3.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.503 | -0.38802 | -0.02194 | -0.00198 | -1E-04 |
| 4 | 2.13017 | 3.719 | -0.22302 | 0.00315 | -0.00208 | 0 |
| 6 | 0 | 3.409 | 0.51985 | 0.01386 | -0.00202 | 2.5E-04 |
| 7 | -1.27527 | 3.714 | 0.26818 | 0.00132 | -0.00345 | 1.5E-04 |
| 8 | -9.40539 | 4.36 | 0.02484 | 0.00847 | -0.00217 | 0 |
| 9 | 0 | 4.557 | 0.12579 | 0.0052 | -0.00118 | 0 |
| 10 | -7.1501 | 4.487 | -0.21371 | 0.02892 | -0.00425 | 0 |
| 11 | 0 | 4.654 | 0.12875 | 0.03797 | -0.00737 | 0 |
| 12 | 0 | 5.157 | 0.90105 | -0.04686 | -0.00148 | 0.00177 |
| 13 | 0 | 5.07 | 0.53482 | -0.06874 | 0.01011 | 0 |
| 14 | 0 | 4.825 | -1.38734 | 0.16847 | -0.02306 | 0.00136 |
| 15 | -4.95876 | 4.522 | 0.11441 | 0.10553 | -0.00978 | 0 |
| 16 | 0 | 5.594 | 0.2162 | 0.00933 | -0.00198 | 0 |
| 17 | 0 | 5.481 | 0.29596 | -0.00877 | -0.0018 | -0.00188 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.232 | mm | 0.0249 | printed | TABLE-US-00001 or the text next to it |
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
