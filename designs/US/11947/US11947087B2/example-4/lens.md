# Miniature camera lens, 5 elements, 3.63 mm, f/1.8

- lens: US11947087B2/example-4
- source: US11947087B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.63
- f_number: 1.8
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens including
five lenses of +-0+- refractive powers". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.63 mm at f/1.8, with a half field of 38.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3545 | air | stop |
| 2 | 1.3717 | 0.6198 | 1.544 / 55.86 | element 1, asphere |
| 3 | 3.2869 | 0.04 | air | asphere |
| 4 | 3.0632 | 0.205 | 1.671 / 19.48 | element 2, asphere |
| 5 | 2.5296 | 0.3586 | air | asphere |
| 6 | infinity | 0.3945 | 1.535 / 55.66 | element 3, asphere |
| 7 | infinity | 0.3689 | air | asphere |
| 8 | -4.7497 | 0.5605 | 1.544 / 55.86 | element 4, asphere |
| 9 | -1.1692 | 0.2 | air | asphere |
| 10 | 12.5129 | 0.4497 | 1.535 / 55.66 | element 5, asphere |
| 11 | 1.1010 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 13 | infinity | 0.5015 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.08649794 | -1.360465E-02 | 2.106143E-01 | -1.728106E+00 | 7.606057E+00 | -1.988381E+01 | 3.154501E+01 | -2.987138E+01 | 1.550235E+01 | -3.405623E+00 |
| 3 | 0.5159893 | -3.742858E-01 | -1.49042E+00 | 1.566564E+01 | -6.232724E+01 | 1.457249E+02 | -2.132905E+02 | 1.913685E+02 | -9.612243E+01 | 2.067931E+01 |
| 4 | 0.9875174 | -4.641731E-01 | -1.396205E+00 | 1.719896E+01 | -6.958586E+01 | 1.639847E+02 | -2.41778E+02 | 2.187706E+02 | -1.107379E+02 | 2.393955E+01 |
| 5 | -1.10367 | 1.27631E-02 | -2.905771E+00 | 2.847458E+01 | -1.418627E+02 | 4.402548E+02 | -8.706507E+02 | 1.065753E+03 | -7.353614E+02 | 2.189109E+02 |
| 6 | -1 | -2.345572E-02 | -2.564865E+00 | 1.987389E+01 | -9.32496E+01 | 2.735745E+02 | -5.057554E+02 | 5.721784E+02 | -3.621831E+02 | 9.868621E+01 |
| 7 | -1 | -1.242622E-01 | -5.128998E-02 | -5.77082E-01 | 3.180935E+00 | -8.388006E+00 | 1.2763E+01 | -1.142003E+01 | 5.596458E+00 | -1.143E+00 |
| 8 | 0 | 7.646192E-02 | -4.6823E-01 | 1.109443E+00 | -2.1903E+00 | 2.967309E+00 | -2.642098E+00 | 1.464422E+00 | -4.520453E-01 | 5.913427E-02 |
| 9 | -2.295281 | 7.088234E-02 | -2.701391E-01 | 4.258682E-01 | -4.463583E-01 | 3.122519E-01 | -1.161675E-01 | 1.213908E-02 | 4.1022E-03 | -9.174172E-04 |
| 10 | 21.71846 | -3.537949E-01 | 2.239803E-01 | -5.047134E-02 | -1.415896E-02 | 1.543293E-02 | -5.737179E-03 | 1.142934E-03 | -1.195857E-04 | 5.141248E-06 |
| 11 | -5.799982 | -2.159761E-01 | 1.903744E-01 | -1.263921E-01 | 5.868501E-02 | -1.854378E-02 | 3.822763E-03 | -4.833352E-04 | 3.346811E-05 | -9.505715E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.63 | mm | 0.0145 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 1.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 18, 19.
- Field: the patent also prints the image height 2.93 mm.
