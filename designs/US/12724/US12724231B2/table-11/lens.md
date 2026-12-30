# Wide-angle lens, 8 elements, 6.253 mm, f/1.641

- lens: US12724231B2/table-11
- source: US12724231B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, Forbes Qcon
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.253
- f_number: 1.641
- half_field_deg: 50.745
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It
has 8 elements and 14 aspheric surfaces. The focal length is 6.253 mm at f/1.641, with a half field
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
- F-number 1.641 (focal length divided by entrance pupil diameter).
- Half field: 50.745 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -89.4890 | 0.9 | 1.775 / 49.6 | element 1 |
| 2 | 4.9610 | 1.838 | air |  |
| 3 | 385.844 | 3.483 | 1.619 / 25.6 | element 2, Forbes Qcon |
| 4 | -12.6410 | 0.3 | air | Forbes Qcon |
| 5 | infinity | 0.758 | air | stop |
| 6 | -7.4360 | 1.619 | 1.538 / 56.0 | element 3, Forbes Qcon |
| 7 | -6.3320 | 0.6 | air | Forbes Qcon |
| 8 | 16.6730 | 3.501 | 1.742 / 49.1 | element 4, Forbes Qcon |
| 9 | -9.5000 | 0.688 | air | Forbes Qcon |
| 10 | -18.2670 | 1.2 | 1.662 / 21.2 | element 5, Forbes Qcon |
| 11 | 11.9970 | 0.851 | air | Forbes Qcon |
| 12 | 15.4520 | 4 | 1.538 / 56.0 | element 6, Forbes Qcon |
| 13 | -12.5960 | 0.795 | air | Forbes Qcon |
| 14 | 9.4340 | 1.2 | 1.619 / 25.6 | element 7, Forbes Qcon |
| 15 | 4.5620 | 0.84 | air | Forbes Qcon |
| 16 | 6.8820 | 2.649 | 1.538 / 56.0 | element 8, Forbes Qcon |
| 17 | 38.3690 | 0.278 | air | Forbes Qcon |
| 18 | infinity | 0.9 | 1.518 / 64.2 | filter or cover glass |
| 19 | infinity | 3.599 | air | to the image |

Materials are index / Abbe number.

| surface | K | r_norm | Q0 | Q1 | Q2 | Q3 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.634 | -0.01279 | 0.00251 | -6.4E-04 | 0 |
| 4 | -11.4966 | 3.511 | 0.10544 | 0.00482 | -0.0012 | 0 |
| 6 | 0 | 3.553 | 0.38286 | -0.01619 | 3.3E-04 | 0 |
| 7 | -0.99671 | 3.967 | 0.09579 | -0.01965 | 4.2E-04 | 0 |
| 8 | -2.8645 | 4.734 | -0.12934 | 0.00462 | -0.00148 | 0 |
| 9 | 0 | 4.943 | 0.02519 | -3E-04 | -9E-04 | 0 |
| 10 | -36.6382 | 4.693 | -0.26224 | -0.00715 | 0.00108 | 0 |
| 11 | 0 | 4.835 | -0.09851 | -0.01015 | -0.00438 | 0 |
| 12 | 0 | 5.221 | 0.37017 | -3.9E-04 | -0.00609 | 0.00111 |
| 13 | 0 | 5.178 | -0.2246 | 0.06538 | -0.00314 | 0 |
| 14 | 0 | 4.725 | -1.87037 | 0.20578 | -0.02402 | 0 |
| 15 | -4.32642 | 4.808 | -0.62107 | 0.21278 | -0.03105 | 0 |
| 16 | -0.02804 | 5.337 | -1.02695 | 0.10462 | -0.04152 | 0.00122 |
| 17 | 2.01537 | 5.387 | -0.34726 | -0.00228 | -0.01443 | -0.00127 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.253 | mm | 0.025 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 50.745 deg | 5.145 | mm | 0.026 | printed | Table 22 in text.md |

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
