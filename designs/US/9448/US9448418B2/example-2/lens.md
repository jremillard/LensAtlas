# Zoom lens, 13 elements, 16.46 to 48.48 mm, f/3.6 to 5.78

- lens: US9448418B2/example-2
- source: US9448418B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.46 to 48.48
- f_number: 3.6 to 5.78
- half_field_deg: 45.2 to 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements and 6 aspheric surfaces. The focal length is 16.46 to 48.48 mm at f/3.6 to 5.78, with a
half field of 45.2 to 16.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 16.46 | 3.6 | 45.2 | 0.7 | 14.27 | 2.2 | 2.409839 |
| 2 | 27.93 | 4.59 | 27.5 | 9.53 | 7.8 | 12.77 | 2.40711 |
| 3 | 48.48 | 5.78 | 16.2 | 21.85 | 3.5 | 24.99 | 2.393693 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.9105 | 1.36 | 1.92286 / 18.9 | element 1 |
| 2 | 35.0001 | 5.2 | 1.83481 / 42.73 | element 2 |
| 3 | 167.5423 | d3 | air |  |
| 4 | 49.8366 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 9.6485 | 5.4 | air |  |
| 6 | -85.9339 | 1.05 | 1.58313 / 59.46 | element 4, asphere |
| 7 | 24.1078 | 0.1 | air | asphere |
| 8 | 17.3776 | 2.5 | 1.94595 / 17.98 | element 5 |
| 9 | 41.482 | d9 | air |  |
| 10 | infinity | 1.3 | air | stop |
| 11 | 12.5793 | 2.4 | 1.80348 / 40.44 | element 6, asphere |
| 12 | 36.0651 | 1.87 | air | asphere |
| 13 | -214748.3648 | 0.71 | 1.8 / 29.84 | element 7 |
| 14 | 12.0002 | 4 | 1.497 / 81.54 | element 8 |
| 15 | -11.7909 | 2.2 | air |  |
| 16 | -40.4311 | 1 | 1.58313 / 59.46 | element 9, asphere |
| 17 | 43.7015 | 4.55 | air | asphere |
| 18 | 34.33 | 2.8 | 1.804 / 46.58 | element 10 |
| 19 | -44.8234 | 3.8 | air |  |
| 20 | -30.985 | 0.81 | 1.82 / 35.43 | element 11 |
| 21 | 23.6781 | 3.5 | 1.62651 / 37.07 | element 12 |
| 22 | -156.9115 | d22 | air |  |
| 23 | 294.1591 | 2.4 | 1.834 / 37.16 | element 13 |
| 24 | -121.9693 | 11.83 | air |  |
| 25 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 3.7983462E-04 | -4.7669514E-04 | 1.2923426E-04 | -1.4331584E-05 | 4.6028189E-08 | 5.3354211E-08 | 2.8890599E-09 |
| 7 | 0 | -1.371351E-04 | -1.8513738E-04 | 4.4407209E-05 | -1.9289691E-06 | -7.1751079E-07 | 9.5172686E-09 | 8.6478543E-09 |
| 11 | 0 | 8.211435E-05 | 3.6614246E-05 | 4.7713523E-05 | -7.6044525E-06 | -1.7726691E-06 | 9.2529202E-07 | -1.0318519E-07 |
| 12 | 0 | 8.3595692E-05 | 2.7079843E-04 | -4.3006378E-05 | 2.8900666E-05 | -5.7702563E-06 | 2.712062E-07 | -7.5099819E-09 |
| 16 | 0 | -2.895211E-04 | 2.399747E-04 | -2.1646424E-05 | 6.5947442E-07 | 5.234958E-08 | 8.2004698E-10 | -6.4096538E-11 |
| 17 | 0 | -6.2156786E-05 | 1.7426031E-04 | -1.4987524E-05 | 8.3858816E-07 | -9.6944745E-09 | -4.6547635E-10 | -9.882636E-12 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -7.9004021E-11 | -1.9212654E-11 | -1.6361184E-12 | -3.3626876E-14 | -3.9834365E-15 | -9.201766E-16 | -7.6222606E-17 |
| 7 | 6.601015E-10 | -2.5529911E-11 | -1.1352628E-11 | -1.2246918E-12 | -1.3081256E-14 | 1.2100075E-14 | 1.9905151E-15 |
| 11 | 2.4378472E-09 | -9.9004763E-10 | 1.3072428E-11 | 3.1468E-11 | 3.7323465E-12 | -3.3490212E-13 | -7.6450719E-14 |
| 12 | 1.9730052E-08 | -3.1874785E-10 | -4.9589636E-10 | -7.1860341E-11 | 7.3185676E-12 | 6.0578766E-12 | -8.0673594E-13 |
| 16 | -1.6473447E-11 | -3.1780447E-12 | -7.0899542E-13 | -1.2752466E-13 | -2.4558084E-15 | -3.5184627E-15 | 1.5247473E-15 |
| 17 | -2.4443583E-12 | -1.0286381E-12 | -3.2394496E-13 | -7.1484719E-14 | -2.2161242E-14 | -2.3497226E-15 | -1.0562438E-15 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 6 | -1.6207022E-17 | 5.5948006E-18 | 6.4021482E-19 | -6.8206237E-20 |
| 7 | 1.0147215E-16 | -1.7184201E-17 | -3.0519672E-18 | 2.3099215E-19 |
| 11 | -1.5072491E-14 | 2.229989E-16 | 6.0140766E-16 | -4.1905599E-17 |
| 12 | -1.7788432E-14 | -1.1716156E-15 | 1.3688371E-15 | -8.3678512E-17 |
| 16 | 6.9877083E-16 | 8.4448306E-17 | -8.9863419E-18 | 8.4562781E-18 |
| 17 | 3.1560687E-16 | 1.5446758E-16 | 5.3836889E-18 | -4.2910507E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.46 | mm | 0.0658 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 27.93 | mm | 0.112 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 48.48 | mm | 0.194 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
