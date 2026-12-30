# Wide-angle lens, 4 elements, 1.72 mm, f/2.18

- lens: US12117669B2/table-11
- source: US12117669B2
- example: Table 11, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.72
- f_number: 2.18
- half_field_deg: 49.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optics Co., Ltd. from the patent "Optical imaging lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 1.72 mm at f/2.18, with a
half field of 49.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0003 behind surface 1, as printed in the patent.
- F-number 2.18 (focal length divided by entrance pupil diameter).
- Half field: 49.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3435 | 0.2953 | 1.55 / 56.1 | element 1, asphere |
| 2 | 7.3091 | 0.1121 | air | asphere |
| 3 | 2.2345 | 0.22 | 1.67 / 20.4 | element 2, asphere |
| 4 | 1.5429 | 0.0817 | air | asphere |
| 5 | 4.1511 | 0.99 | 1.55 / 56.1 | element 3, asphere |
| 6 | -0.8018 | 0.2948 | air | asphere |
| 7 | 0.9449 | 0.319 | 1.64 / 23.5 | element 4, asphere |
| 8 | 0.5145 | 0.4705 | air | asphere |
| 9 | infinity | 0.231 | 1.52 / 64.2 | filter or cover glass |
| 10 | infinity | 0.1307 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 32.3317 | -8.3962E-03 | -4.3273E-04 | -8.1568E-05 | 1.3488E-06 | -1.0364E-05 | -3.3871E-06 | -6.6631E-06 | -3.5021E-06 | -3.9409E-06 |
| 2 | 0.2082 | -6.2359E-02 | -4.8011E-03 | -1.2519E-03 | -4.4485E-05 | 0 | 0 | 0 | 0 | 0 |
| 3 | -88.0618 | -1.1944E-01 | -2.254E-02 | -5.8288E-03 | -2.2239E-03 | -6.7478E-04 | -2.17E-04 | -7.3423E-05 | -2.4503E-05 | -9.219E-06 |
| 4 | -4.6637 | -2.2462E-01 | -1.1946E-02 | -6.8134E-03 | -1.1176E-03 | -4.4667E-04 | -1.6033E-05 | -5.1386E-05 | 7.6049E-06 | 6.1187E-06 |
| 5 | -87.6055 | 2.3906E-02 | -1.7438E-03 | 1.0302E-03 | 2.7985E-04 | 7.2779E-05 | 8.3902E-05 | 9.5905E-06 | 1.613E-05 | 1.5519E-05 |
| 6 | -0.7268 | 6.7669E-02 | 4.1588E-02 | 1.2852E-02 | 2.3058E-03 | -1.1897E-03 | -2.6273E-04 | 7.4655E-05 | 1.3544E-04 | 3.3281E-05 |
| 7 | -7.3587 | -5.4558E-01 | 3.5448E-02 | 2.5268E-04 | -7.2025E-04 | 1.6625E-03 | -9.3401E-04 | 3.7476E-04 | -2.0119E-04 | 6.3095E-05 |
| 8 | -1 | -2.6261E+00 | 4.4877E-01 | -1.3491E-01 | 5.0519E-02 | -1.487E-02 | 6.5559E-03 | -2.5184E-03 | 5.7537E-04 | -3.991E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.72 | mm | 0.0315 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.639 for 1.64 / 23.5 the focal length is 1.715 mm and the rays meet; with the printed ones it is
  1.695 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
- The aspheric terms fall off so slowly with the power that they seem to be meant for a height
  divided by a normalization radius, or for another form of polynomial. The patent does not tell a
  radius. With the terms as printed the rays near the axis meet, but not those of the field.
