# Wide-angle lens, 8 elements, 6.235 mm, f/1.62

- lens: US12724231B2/table-9
- source: US12724231B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.235
- f_number: 1.62
- half_field_deg: 50.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.235 mm at f/1.62, with a half field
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
| 1 | -92.5510 | 0.9 | 1.775 / 49.6 | element 1 |
| 2 | 4.9820 | 1.827 | air |  |
| 3 | 367.416 | 3.466 | 1.619 / 25.6 | element 2, Forbes Qcon |
| 4 | -12.2260 | 0.302 | air | Forbes Qcon |
| 5 | infinity | 0.817 | air | stop |
| 6 | -7.4780 | 1.582 | 1.538 / 56.0 | element 3, Forbes Qcon |
| 7 | -6.4610 | 0.6 | air | Forbes Qcon |
| 8 | 16.4200 | 3.501 | 1.742 / 49.1 | element 4, Forbes Qcon |
| 9 | -9.4860 | 0.688 | air | Forbes Qcon |
| 10 | -16.5040 | 1.2 | 1.662 / 21.2 | element 5, Forbes Qcon |
| 11 | 11.3830 | 0.718 | air | Forbes Qcon |
| 12 | 13.3880 | 4 | 1.538 / 56.0 | element 6, Forbes Qcon |
| 13 | -13.9470 | 0.468 | air | Forbes Qcon |
| 14 | 8.5780 | 1.2 | 1.619 / 25.6 | element 7, Forbes Qcon |
| 15 | 4.7140 | 1.055 | air | Forbes Qcon |
| 16 | 6.9630 | 2.857 | 1.538 / 56.0 | element 8, Forbes Qcon |
| 17 | 28.4440 | 0.278 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.518 / 64.2 | filter or cover glass |
| 19 | infinity | 3.619 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.68 | 0.00176 | 0.00267 | -7.9E-04 | 0 |
| 4 | -8.98358 | 3.561 | 0.05084 | -0.00404 | -0.00221 | 0 |
| 6 | 0 | 3.51 | 0.28557 | -0.02578 | -0.00201 | 0 |
| 7 | -1.03883 | 3.946 | 0.09549 | -0.03124 | -0.00182 | 0 |
| 8 | -2.85853 | 4.732 | -0.10866 | 0.00665 | -6.9E-04 | 0 |
| 9 | 0 | 4.919 | 0.06213 | 0.00164 | 1.9E-04 | 0 |
| 10 | -35.9411 | 4.711 | -0.23178 | -0.00776 | 0.00472 | 0 |
| 11 | 0 | 4.827 | -0.16856 | -0.00687 | -0.00103 | 0 |
| 12 | 0 | 5.225 | 0.38283 | 0.01402 | -0.00745 | 0.00177 |
| 13 | 0 | 5.115 | -0.24937 | 0.07654 | -0.00253 | 0 |
| 14 | 0 | 4.742 | -2.03716 | 0.21786 | -0.01574 | 0 |
| 15 | -4.35358 | 4.726 | -0.65158 | 0.22282 | -0.0197 | 0 |
| 16 | 0 | 5.37 | -1.0372 | 0.10875 | -0.03943 | 0 |
| 17 | 0 | 5.432 | -0.38337 | -0.00801 | -0.01291 | -0.00235 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.235 | mm | 0.0249 | printed | TABLE-US-00009 or the text next to it |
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
