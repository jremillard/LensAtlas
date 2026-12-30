# Wide-angle lens, 8 elements, 6.253 mm, f/1.62

- lens: US12724231B2/table-19
- source: US12724231B2
- example: Table 19, TABLE-US-00019 in text.md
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
| 2 | 4.8910 | 1.933 | air |  |
| 3 | -214.419 | 3.46 | 1.619 / 25.6 | element 2, Forbes Qcon |
| 4 | -11.7590 | 0.3 | air | Forbes Qcon |
| 5 | infinity | 0.749 | air | stop |
| 6 | -7.4560 | 1.85 | 1.538 / 56.0 | element 3, Forbes Qcon |
| 7 | -5.9000 | 0.6 | air | Forbes Qcon |
| 8 | 15.6010 | 3.328 | 1.742 / 49.1 | element 4, Forbes Qcon |
| 9 | -9.9670 | 0.688 | air | Forbes Qcon |
| 10 | -19.4510 | 1.2 | 1.662 / 21.2 | element 5, Forbes Qcon |
| 11 | 11.6980 | 0.72 | air | Forbes Qcon |
| 12 | 14.3750 | 4 | 1.538 / 56.0 | element 6, Forbes Qcon |
| 13 | -9.6850 | 0.4 | air | Forbes Qcon |
| 14 | -14.9820 | 1.4 | 1.619 / 25.6 | element 7 |
| 15 | 17.0540 | 0.916 | air | Forbes Qcon |
| 16 | 8.3590 | 2.618 | 1.538 / 56.0 | element 8, Forbes Qcon |
| 17 | 49.0830 | 0.278 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.518 / 64.2 | filter or cover glass |
| 19 | infinity | 3.621 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.605 | -0.10166 | -1.1E-04 | -0.00108 | 0 |
| 4 | -5.48857 | 3.674 | 0.12055 | 0.01004 | -0.00183 | 0 |
| 6 | 0 | 3.774 | 0.48244 | -0.00536 | -7.5E-04 | 0 |
| 7 | -0.81443 | 4.183 | 0.14552 | -0.00901 | -1.6E-04 | 0 |
| 8 | -1.91589 | 5.016 | -0.1181 | 0.01795 | -0.00485 | 0 |
| 9 | 0 | 5.113 | 0.0684 | 0.01695 | -0.00504 | 0 |
| 10 | -46.3935 | 4.778 | -0.28617 | 0.03593 | -0.00984 | 0 |
| 11 | 0 | 4.74 | -0.09694 | 0.06397 | -0.01835 | 0 |
| 12 | 0 | 5.171 | 0.47855 | 0.01311 | -0.02347 | 0.00458 |
| 13 | 0 | 5.125 | 0.39138 | -0.07935 | 0.01667 | 0 |
| 15 | -6.16861 | 4.697 | 0.24485 | 0.11956 | -0.02443 | 0 |
| 16 | 0 | 5.305 | -0.41985 | 0.06729 | -0.03516 | 0 |
| 17 | 0 | 5.338 | -0.20599 | -0.01634 | -0.01624 | -0.00655 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.253 | mm | 0.025 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.745 deg | 5.145 | mm | 0.030 | printed | Table 22 in text.md |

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
