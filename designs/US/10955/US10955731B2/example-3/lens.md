# Projection zoom lens with an image inside, 23 elements, 1 to 1.1 mm, f/2.4 to 2.49

- lens: US10955731B2/example-3
- source: US10955731B2
- example: Example 3, in text.md
- type: projection lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.1
- f_number: 2.4 to 2.49
- half_field_deg: 68.4 to 66.6
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens with an image inside by Fujifilm from the patent "Imaging optical system,
projection display device, and imaging apparatus". It has 23 elements with 4 aspheric surfaces. The
focal length is 1 to 1.1 mm at f/2.4 to 2.49, with a half field of 68.4 to 66.6 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 35.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d26 | d29 | d40 | object distance |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.4 | 68.4 | 19.5352 | 3.1043 | 0.4055 | 151 |
| 2 | 1.1 | 2.49 | 66.6 | 18.1739 | 3.5351 | 1.336 | 151 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.4992 | 1.1189 | 1.53158 / 55.08 | asphere |
| 2 | -80.686 | 0.7184 | air | asphere |
| 3 | 9.6798 | 0.3596 | 1.7725 / 49.60 |  |
| 4 | 4.6597 | 1.032 | air |  |
| 5 | 7.023 | 0.2498 | 1.84666 / 23.78 |  |
| 6 | 3.6203 | 0.9385 | air |  |
| 7 | 6.2157 | 0.2198 | 1.7725 / 49.60 |  |
| 8 | 2.8299 | 3.3271 | air |  |
| 9 | -3.9797 | 1.3704 | 1.48749 / 70.44 |  |
| 10 | -14.461 | 0.0864 | air |  |
| 11 | -9.6753 | 1.5042 | 1.51742 / 52.43 |  |
| 12 | -6.1983 | 0.506 | air |  |
| 13 | 17.0509 | 0.4524 | 1.80518 / 25.45 |  |
| 14 | -77.0485 | 0.3472 | air |  |
| 15 | infinity | 2.2863 | 1.7725 / 49.60 |  |
| 16 | -11.5596 | 8.5111 | air |  |
| 17 | 8.0765 | 2.4741 | 1.497 / 81.54 |  |
| 18 | -6.3664 | 0.2597 | 1.84666 / 23.78 |  |
| 19 | -19.2198 | 0.0436 | air |  |
| 20 | infinity | 0.2498 | 1.84666 / 23.78 |  |
| 21 | 5.7933 | 3.0712 | 1.497 / 81.54 |  |
| 22 | -8.2588 | 0.637 | air |  |
| 23 | -4.254 | 0.6793 | 1.51007 / 56.24 | asphere |
| 24 | -3.9026 | 5.4671 | air | asphere |
| 25 | 13.9738 | 1.725 | 1.80518 / 25.45 |  |
| 26 | -96.4104 | d26 | air |  |
| 27 | 9.4762 | 0.1998 | 1.84666 / 23.78 |  |
| 28 | 4.898 | 1.7003 | 1.8061 / 33.27 |  |
| 29 | infinity | d29 | air |  |
| 30 | 35.8629 | 0.1998 | 1.84666 / 23.78 |  |
| 31 | 5.0353 | 1.8454 | 1.48749 / 70.44 |  |
| 32 | -16.8042 | 0.1638 | air |  |
| 33 | 11.8313 | 0.4924 | 1.80518 / 25.45 |  |
| 34 | infinity | 0 | air |  |
| 35 | infinity | 3.7897 | air | stop |
| 36 | -3.9288 | 0.1998 | 1.7725 / 49.60 |  |
| 37 | 5.95 | 1.5626 | 1.497 / 81.54 |  |
| 38 | -5.95 | 0.08 | air |  |
| 39 | 19.5907 | 1.655 | 1.497 / 81.54 |  |
| 40 | -4.9591 | d40 | air |  |
| 41 | 28.6953 | 0.7469 | 1.84666 / 23.78 |  |
| 42 | -28.6953 | 2.5458 | air |  |
| 43 | infinity | 5.2049 | 1.51633 / 64.14 | plane plate |
| 44 | infinity | 0 | air |  |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.761482686 | 4.51236196E-02 | -1.26832345E-02 | 1.18649237E-03 | 1.025752E-03 | -4.79061453E-04 | 5.43139003E-05 | 1.68123648E-05 | -5.47284336E-06 | 1.0463897E-07 | 1.61246044E-07 | -1.79799994E-08 | -1.8925927E-09 | 4.20390648E-10 | 7.54048375E-13 | -4.17610873E-12 | 1.61892939E-13 | 1.56801092E-14 | -9.5858413E-16 |
| 2 | -1.034882007 | 5.29493625E-02 | -2.37174957E-02 | 6.16545515E-03 | -3.50714107E-04 | -1.9632553E-04 | 5.35497728E-06 | 2.4270466E-05 | -5.52289167E-06 | -4.2836778E-07 | 2.82413489E-07 | -1.49899687E-08 | -5.75522421E-09 | 6.94734821E-10 | 4.37519396E-11 | -1.02641668E-11 | 1.33001883E-13 | 5.29763279E-14 | -2.50709553E-15 |
| 23 | -2.01012276 | 0 | 5.56563185E-03 | -1.65861101E-03 | 2.60607923E-03 | -1.63344667E-03 | 9.3674351E-05 | 2.4866459E-04 | -8.0974085E-05 | -7.32412644E-06 | 8.90299508E-06 | -1.14608865E-06 | -3.5982382E-07 | 1.05132658E-07 | 2.20234253E-09 | -3.28323187E-09 | 1.96286547E-10 | 3.61083968E-11 | -3.55947028E-12 |
| 24 | -2.40818506 | 0 | 4.29582309E-03 | -4.31415588E-04 | 2.36523159E-04 | 4.00351E-04 | -3.56136045E-04 | 1.31786922E-06 | 6.22012977E-05 | -1.18625104E-05 | -3.73526892E-06 | 1.27405227E-06 | 5.91018853E-08 | -5.70456948E-08 | 2.58032203E-09 | 1.20000939E-09 | -1.13308152E-10 | -9.79537045E-12 | 1.25650796E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length (absolute value) | position 1 | 1 | mm | 0.004 | printed | Table 9 |
| f_2 | focal length (absolute value) | position 2 | 1.1 | mm | 0.0044 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent scales all lengths so that the focal length of the first position is 1.
- The light makes a real image inside the lens, between the front and the rear part. A usual sign
  rule makes the focal length negative. The patent prints its absolute value.
- The patent writes K where 1+K stands in the usual formula (1 is a sphere). Here 1 is subtracted.
- Two flat mirrors fold the light. They are left out here and the path is drawn straight: the
  thickness of surface 16 is the sum 4.7366 + 3.7745, that of surface 26 the sum 10.8579 + DD[26] of
  the zoom table.
- The table was read by an AI from the text of the patent and traced before it was taken.
