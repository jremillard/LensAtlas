# Wide-angle lens, 13 elements, 4.76 mm, f/2.89

- lens: US9568715B2/example-3
- source: US9568715B2
- example: Example 3, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 13
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 2.89
- half_field_deg: 45.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has
13 elements and 10 aspheric surfaces. The focal length is 4.76 mm at f/2.89, with a half field of
45.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200.0725 | 0.72 | 1.92286 / 20.88 | element 1 |
| 2 | 14.1226 | 1.66 | air |  |
| 3 | infinity | 10.8 | 1.78472 / 25.68 |  |
| 4 | infinity | 0.04 | air |  |
| 5 | infinity | 1.59 | 1.59282 / 68.63 | element 2 |
| 6 | -23.0924 | 0.1 | air |  |
| 7 | 10.6528 | 2.19 | 1.62263 / 58.16 | element 3, asphere |
| 8 | -24.4566 | 0.3 | air | asphere |
| 9 | -29.7988 | 0.56 | 2.001 / 29.13 | element 4 |
| 10 | 5.5569 | 0.59 | air |  |
| 11 | 16.1885 | 2.13 | 1.94595 / 17.98 | element 5 |
| 12 | -8.5478 | 0.55 | 1.883 / 40.76 | element 6 |
| 13 | 10.4153 | 0.3 | air |  |
| 14 | 29.9779 | 0.87 | 1.82115 / 24.06 | element 7, asphere |
| 15 | -2435.4786 | 7.35 | air | asphere |
| 16 | infinity | 0.6 | air | stop |
| 17 | 6.0972 | 3 | 1.5176 / 63.5 | element 8, asphere |
| 18 | -21.7121 | 0.8 | air | asphere |
| 19 | -44.2647 | 0.6 | 1.7725 / 49.47 | element 9, asphere |
| 20 | 20 | 5.88 | air | asphere |
| 21 | 6.5101 | 3.31 | 1.497 / 81.61 | element 10 |
| 22 | -15.4226 | 0.57 | 2.00069 / 25.46 | element 11 |
| 23 | 25.1554 | 0.25 | air |  |
| 24 | 8.5001 | 1.98 | 1.50957 / 56.38 | element 12, asphere |
| 25 | -7.317 | 2.33 | air | asphere |
| 26 | -125.8383 | 0.55 | 1.883 / 40.76 | element 13 |
| 27 | 8 | 3.94 | air |  |
| 28 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 29 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0.5223921 | -2.497374E-04 | 3.9766026E-05 | -4.9348639E-05 | 1.0968795E-05 | -2.1717098E-08 | -3.2050322E-07 | -2.6034367E-08 |
| 8 | 3.0387455 | -1.0459004E-05 | 2.957879E-05 | 5.6981864E-05 | -3.1896741E-06 | -8.7375962E-07 | -1.9827163E-07 | -2.4532307E-08 |
| 14 | 5.4127941 | 1.7159267E-03 | -2.5977689E-03 | 5.0709046E-03 | -3.2595198E-03 | 4.1814588E-04 | 5.4145493E-04 | -2.1767728E-04 |
| 15 | -117.96469 | -3.4706338E-04 | 1.4808797E-03 | -1.3579579E-03 | 6.0896409E-04 | -3.3248546E-05 | -1.1804231E-04 | 5.0888274E-05 |
| 17 | -0.75395167 | -2.7921641E-05 | 1.9789253E-05 | 2.4490298E-04 | -3.3734954E-05 | -1.6017001E-05 | 2.1734597E-07 | 8.9422849E-07 |
| 18 | 29.00003 | -9.1914319E-04 | 1.0371036E-03 | 4.4967677E-04 | -1.4660943E-05 | -5.3430129E-05 | -4.2915024E-06 | 3.0757569E-06 |
| 19 | -15.169417 | -2.9612796E-03 | 9.0435452E-04 | 2.467803E-04 | -3.6840335E-05 | -1.3278072E-05 | -2.2480661E-07 | 1.0301605E-06 |
| 20 | 11.578405 | -2.1027124E-03 | 4.6246504E-04 | -5.0358489E-06 | 3.0252568E-05 | 1.243042E-05 | 1.2238234E-07 | -9.1956452E-07 |
| 24 | -1.31124812 | 1.2518121E-03 | -3.2343798E-03 | 1.5447326E-03 | -4.5969915E-04 | -1.852349E-05 | 2.1505147E-05 | 1.0211651E-05 |
| 25 | -2.30907 | 1.3704266E-03 | -2.1242483E-03 | 1.6071454E-03 | -4.4775389E-04 | -5.821337E-06 | 1.8809933E-06 | 6.8425517E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 7 | 2.9434265E-09 | 2.1412163E-09 | 1.6270722E-10 | -4.1446936E-11 | -1.2254434E-11 | -2.2417058E-12 | 7.5677465E-13 |
| 8 | -1.983075E-09 | 4.1016855E-09 | 9.6126827E-10 | 8.3383693E-11 | -5.6020016E-11 | -2.5923188E-11 | 5.0469984E-12 |
| 14 | -1.1248863E-05 | 1.8075679E-05 | -2.3980428E-06 | 0 | 0 | 0 | 0 |
| 15 | 7.1204834E-06 | -8.7789197E-06 | 1.5014206E-06 | 0 | 0 | 0 | 0 |
| 17 | 2.7733954E-07 | 4.3368194E-08 | -2.6086016E-08 | 0 | 0 | 0 | 0 |
| 18 | 1.3552371E-06 | 5.3180129E-08 | -8.1276334E-08 | 0 | 0 | 0 | 0 |
| 19 | 3.8470534E-07 | 8.0406353E-09 | -2.2792474E-08 | 0 | 0 | 0 | 0 |
| 20 | -2.6190445E-07 | -1.5744791E-08 | 3.2621413E-08 | 0 | 0 | 0 | 0 |
| 24 | -4.5206279E-06 | 1.6826024E-07 | 6.798437E-08 | 0 | 0 | 0 | 0 |
| 25 | 2.9178752E-06 | -2.1329917E-06 | 2.9068552E-07 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
