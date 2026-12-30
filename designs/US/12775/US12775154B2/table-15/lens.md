# Wide-angle lens, 8 elements, 6.2431 mm, f/1.6404

- lens: US12775154B2/table-15
- source: US12775154B2
- example: Table 15, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.2431
- f_number: 1.6404
- half_field_deg: 50.75
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.2431 mm at f/1.6404, with a half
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
- F-number 1.6404 (focal length divided by entrance pupil diameter).
- Half field: 50.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -194.790 | 0.9 | 1.775 / 49.6 | element 1 |
| 2 | 5.076 | 2.582 | air |  |
| 3 | -47.903 | 1.798 | 1.662 / 21.2 | element 2, Forbes Qcon |
| 4 | -12.861 | 0.615 | air | Forbes Qcon |
| 5 | infinity | 1.122 | air | stop |
| 6 | 17.139 | 2.672 | 1.748 / 50.1 | element 3, Forbes Qcon |
| 7 | -9.329 | 1.312 | air | Forbes Qcon |
| 8 | -11.648 | 0.9 | 1.662 / 21.2 | element 4, Forbes Qcon |
| 9 | 14.999 | 0.955 | air | Forbes Qcon |
| 10 | 75.270 | 3.268 | 1.537 / 56.0 | element 5, Forbes Qcon |
| 11 | -6.678 | 0.4 | air | Forbes Qcon |
| 12 | 9.279 | 1.7 | 1.537 / 56.0 | element 6, Forbes Qcon |
| 13 | 6.454 | 0.888 | air | Forbes Qcon |
| 14 | 9.650 | 3.225 | 1.537 / 56.0 | element 7, Forbes Qcon |
| 15 | -8.552 | 0.962 | air | Forbes Qcon |
| 16 | -6.428 | 1.1 | 1.662 / 21.2 | element 8, Forbes Qcon |
| 17 | -29.969 | 0.7 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.518 / 64.2 | filter or cover glass |
| 19 | infinity | 3 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.545 | -0.09392 | -0.01375 | -0.00139 | -1.3E-04 |
| 4 | 2.46646 | 3.578 | 0.03093 | -0.01503 | 3E-05 | 0 |
| 6 | 0 | 4.27 | 0.26046 | -0.0147 | 0.00248 | 0 |
| 7 | 0 | 4.344 | 0.2394 | -0.01925 | 0.0046 | 0 |
| 8 | 0 | 4.183 | -0.18661 | -0.0021 | 0.00294 | 0 |
| 9 | -24.825 | 4.537 | 0.18577 | 0.03936 | -0.00295 | 0 |
| 10 | 0 | 5.273 | 0.53596 | -0.00912 | -0.00185 | 0 |
| 11 | -1.74422 | 5.47 | 0.49814 | -0.05579 | 0.01092 | 0 |
| 12 | -4.0306 | 5.8 | -0.4481 | 0.09928 | 0.00383 | 0.01089 |
| 13 | 0 | 5.705 | -3.24052 | 0.278 | -0.02754 | 0 |
| 14 | 0 | 5.688 | -1.16634 | 0.11167 | 0.04804 | -0.01291 |
| 15 | 0 | 5.543 | 0.6609 | 0.00939 | 0.02968 | 0 |
| 16 | -3.14252 | 5.283 | 0.2162 | -0.02635 | 0 | 0 |
| 17 | 0 | 5.292 | 0.48358 | -0.08282 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.2431 | mm | 0.025 | printed | TABLE-US-00015 or the text next to it |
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
