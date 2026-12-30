# Wide-angle lens, 8 elements, 6.241 mm, f/1.62

- lens: US12724231B2/table-5
- source: US12724231B2
- example: Table 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.249
- f_number: 1.62
- half_field_deg: 50.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.249 mm at f/1.62, with a half field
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
| 1 | -255.307 | 0.9 | 1.776 / 49.6 | element 1 |
| 2 | 4.9750 | 2.397 | air |  |
| 3 | -51.7250 | 1.815 | 1.620 / 25.6 | element 2, Forbes Qcon |
| 4 | -8.9060 | 0.646 | air | Forbes Qcon |
| 5 | infinity | 0.8 | air | stop |
| 6 | -5.3440 | 1.606 | 1.539 / 56.0 | element 3, Forbes Qcon |
| 7 | -5.4760 | 0.4 | air | Forbes Qcon |
| 8 | 12.5360 | 3.83 | 1.743 / 49.1 | element 4, Forbes Qcon |
| 9 | -8.3060 | 0.4 | air | Forbes Qcon |
| 10 | -7.7010 | 1.187 | 1.663 / 21.2 | element 5, Forbes Qcon |
| 11 | 45.8130 | 0.4 | air | Forbes Qcon |
| 12 | 499.445 | 3 | 1.539 / 56.0 | element 6, Forbes Qcon |
| 13 | -7.0410 | 0.4 | air | Forbes Qcon |
| 14 | 11.4730 | 1.44 | 1.620 / 25.6 | element 7, Forbes Qcon |
| 15 | 5.4340 | 1.996 | air | Forbes Qcon |
| 16 | 11.6450 | 2.263 | 1.539 / 56.0 | element 8, Forbes Qcon |
| 17 | 4489.017 | 0.7 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.519 / 64.2 | filter or cover glass |
| 19 | infinity | 3.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.484 | -0.56941 | -0.04355 | -0.00389 | -1.9E-04 |
| 4 | 0.72825 | 3.8 | -0.39243 | -0.01439 | -0.00246 | 0 |
| 6 | 0 | 3.481 | 0.67628 | 0.0123 | 6E-04 | 0 |
| 7 | -1.54307 | 3.82 | 0.40105 | 0.02056 | 8.5E-04 | 4.5E-04 |
| 8 | -8.38726 | 4.552 | 0.05797 | 0.02515 | -0.00177 | 0 |
| 9 | 0 | 4.593 | 0.18876 | 0.01343 | -4.2E-04 | 0 |
| 10 | -7.38961 | 4.483 | -0.25385 | 0.0228 | 5E-05 | 0 |
| 11 | 0 | 4.598 | 0.01776 | 0.04605 | -0.00216 | 0 |
| 12 | 0 | 4.801 | 0.552 | -0.0018 | 0.00421 | 0 |
| 13 | 0 | 4.814 | 0.56922 | 0.02455 | 0.01073 | 0 |
| 14 | 0 | 4.605 | -0.97579 | 0.16717 | -0.02092 | 7E-05 |
| 15 | -5.45348 | 4.468 | 0.00583 | 0.09673 | -0.01784 | 0 |
| 16 | 0 | 5.285 | 0.1302 | 0.04066 | -0.00972 | 0 |
| 17 | 0 | 5.265 | 0.0513 | 0.02007 | -0.004 | -0.00104 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.249 | mm | 0.025 | printed | TABLE-US-00005 or the text next to it |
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
