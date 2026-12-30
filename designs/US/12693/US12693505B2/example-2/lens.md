# Wide-angle lens, 6 elements, 1.77 mm, f/2.47

- lens: US12693505B2/example-2
- source: US12693505B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.77
- f_number: 2.47
- half_field_deg: 79.555
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens assembly". It has 6
elements and 10 aspheric surfaces. The focal length is 1.77 mm at f/2.47, with a half field of
79.555 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.47 (focal length divided by entrance pupil diameter).
- Half field: 79.555 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.183 | 0.5 | 1.80 / 46.50 | element 1 |
| 2 | 1.251 | 1.176 | air |  |
| 3 | -7.858 | 0.826 | 1.64 / 23.97 | element 2, asphere |
| 4 | -2.801 | 0.061 | air | asphere |
| 5 | infinity | 0.063 | air | stop |
| 6 | 10.645 | 0.68 | 1.54 / 55.99 | element 3, asphere |
| 7 | -1.964 | 0.04 | air | asphere |
| 8 | 2.327 | 0.33 | 1.68 / 18.15 | element 4, asphere |
| 9 | 1.342 | 0.136 | air | asphere |
| 10 | 2.325 | 1.08 | 1.54 / 55.99 | element 5, asphere |
| 11 | -2.351 | 0.646 | air | asphere |
| 12 | -3.743 | 0.555 | 1.66 / 20.37 | element 6, asphere |
| 13 | 3.127 | 0.193 | air | asphere |
| 14 | infinity | 0.3 | 1.52 / 64.17 | filter or cover glass |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | -32.818 | -1.0535E-01 | 1.0018E-01 | -4.16E-01 | 1.3219E+00 | -2.492E+00 | 2.9325E+00 | -2.0852E+00 | 8.1447E-01 | -1.3405E-01 |
| 4 | -8.2249 | -1.0564E-01 | 1.6012E+00 | -1.6694E+01 | 1.0939E+02 | -4.4727E+02 | 1.1524E+03 | -1.815E+03 | 1.5949E+03 | -5.9834E+02 |
| 6 | -31.756 | 1.4264E-01 | -3.2841E+00 | 4.1713E+01 | -3.0924E+02 | 1.4032E+03 | -3.9628E+03 | 6.7926E+03 | -6.4706E+03 | 2.6282E+03 |
| 7 | 2.6892 | -7.4849E-01 | 5.3613E+00 | -2.6999E+01 | 9.1581E+01 | -2.0761E+02 | 3.0701E+02 | -2.8211E+02 | 1.4521E+02 | -3.1796E+01 |
| 8 | -93.262 | -7.6494E-02 | 5.7454E-01 | -4.0183E+00 | 1.4903E+01 | -3.5224E+01 | 5.3042E+01 | -4.8733E+01 | 2.4737E+01 | -5.279E+00 |
| 9 | -9.9623 | 2.6779E-02 | 1.0544E-01 | -5.758E-01 | 1.3792E+00 | -2.2759E+00 | 2.5846E+00 | -1.8757E+00 | 7.6945E-01 | -1.3415E-01 |
| 10 | -7.1044 | -9.8558E-02 | 2.6839E-01 | -3.4959E-01 | 2.8807E-01 | -1.3878E-01 | 2.6867E-02 | 3.924E-03 | -2.2632E-03 | 2.1949E-04 |
| 11 | -3.8271 | -5.7523E-02 | 8.1363E-02 | -2.0993E-01 | 4.0468E-01 | -4.7925E-01 | 3.5924E-01 | -1.6154E-01 | 3.9652E-02 | -4.0844E-03 |
| 12 | -42.46 | -3.9168E-01 | 4.7802E-01 | -7.0831E-01 | 7.8366E-01 | -5.8086E-01 | 2.7605E-01 | -7.8817E-02 | 1.2176E-02 | -7.7868E-04 |
| 13 | -60.962 | -8.7448E-02 | 4.1227E-02 | -2.248E-02 | 1.0155E-02 | -2.9812E-03 | 4.3537E-04 | 5.5143E-06 | -1.0151E-05 | 8.91E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.0418 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17, 1.544 for 1.54 /
  55.99, 1.635 for 1.64 / 23.97, 1.661 for 1.66 / 20.37 the focal length is 1.775 mm and the rays
  meet; with the printed ones it is 1.805 mm. These finer indices are those of common plastics and
  glasses with the same Abbe number, our choice.
