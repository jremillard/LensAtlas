# Miniature camera lens, 4 elements, 1.84 mm, f/2.07

- lens: US12674962B2/example-2
- source: US12674962B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.84
- f_number: 2.07
- half_field_deg: 43.955
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens assembly and
photographing module". It has 4 elements and 8 aspheric surfaces. The focal length is 1.84 mm at
f/2.07, with a half field of 43.955 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.07 (focal length divided by entrance pupil diameter).
- Half field: 43.955 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.107 | air | stop |
| 2 | 0.907 | 0.289 | 1.54 / 55.99 | element 1, asphere |
| 3 | 2.589 | 0.233 | air | asphere |
| 4 | 32.446 | 0.19 | 1.67 / 19.24 | element 2, asphere |
| 5 | 6.857 | 0.123 | air | asphere |
| 6 | -1.109 | 0.39 | 1.54 / 55.99 | element 3, asphere |
| 7 | -0.597 | 0.078 | air | asphere |
| 8 | 0.798 | 0.255 | 1.54 / 55.99 | element 4, asphere |
| 9 | 0.464 | 0.423 | air | asphere |
| 10 | infinity | 0.145 | 1.52 / 64.17 | filter or cover glass |
| 11 | infinity | 0.343 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -5.5482 | 6.4942E-01 | 1.2061E+01 | -4.2051E+02 | 7.453E+03 | -8.0733E+04 | 5.448E+05 | -2.2368E+06 | 5.1155E+06 | -5.0033E+06 | 0 | 0 | 0 | 0 | 0 |
| 3 | -56.81 | 2.086E-01 | -6.3867E+00 | 1.3526E+02 | -2.5699E+03 | 2.9367E+04 | -2.0605E+05 | 8.6457E+05 | -1.9904E+06 | 1.9327E+06 | 0 | 0 | 0 | 0 | 0 |
| 4 | -99 | -1.0465E+00 | 1.8482E+00 | -1.1222E+02 | 1.5308E+03 | -1.278E+04 | 6.5102E+04 | -2.065E+05 | 4.1349E+05 | -4.1181E+05 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | -2.5834E-01 | 2.018E+00 | -9.6801E+01 | 1.292E+03 | -9.7079E+03 | 4.3891E+04 | -1.1936E+05 | 1.8199E+05 | -1.1939E+05 | 0 | 0 | 0 | 0 | 0 |
| 6 | -10.497 | 2.9167E-01 | -1.9383E+00 | -1.7739E+01 | 4.5089E+02 | -3.1151E+03 | 1.0735E+04 | -2.0355E+04 | 2.0428E+04 | -8.5447E+03 | 0 | 0 | 0 | 0 | 0 |
| 7 | -1.0906 | -4.5217E-02 | -6.713E-01 | 3.27E+01 | -3.1556E+02 | 1.5757E+03 | -4.2386E+03 | 6.2765E+03 | -4.8553E+03 | 1.54E+03 | 0 | 0 | 0 | 0 | 0 |
| 8 | -1 | -2.9426E+00 | 8.8408E+00 | -1.9788E+01 | 1.1041E+01 | 1.2035E+02 | -5.2851E+02 | 1.1963E+03 | -1.7541E+03 | 1.7658E+03 | -1.2357E+03 | 5.9221E+02 | -1.8564E+02 | 3.4311E+01 | -2.836E+00 |
| 9 | -1 | -4.2402E+00 | 1.6823E+01 | -6.0776E+01 | 1.7679E+02 | -3.9681E+02 | 6.7667E+02 | -8.7035E+02 | 8.3869E+02 | -5.9915E+02 | 3.1165E+02 | -1.1442E+02 | 2.8048E+01 | -4.1142E+00 | 2.7285E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.84 | mm | 0.0298 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.17, 1.544 for 1.54 /
  55.99, 1.671 for 1.67 / 19.24 the focal length is 1.846 mm and the rays meet; with the printed
  ones it is 1.864 mm. These finer indices are those of common plastics and glasses with the same
  Abbe number, our choice.
