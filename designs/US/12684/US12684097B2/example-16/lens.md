# Wide projection lens with intermediate picture

- lens: US12684097B2/example-16
- source: US12684097B2
- example: Example 16, tables 61A to 63 in text.md
- type: projection lens
- elements: 24
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Wide projection lens that forms an intermediate picture inside. The screen is on the side of surface
1, the display behind the last surface. By FUJIFILM Corporation, from the patent "Image forming
optical system, projection type display device, and imaging apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 33. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d27 | d31 | d33 | d44 |
|---|---|---|---|---|---|---|---|
| 1 | -5.1 | 2.04 | 66.2 | 9.04 | 16.19 | 15.32 | 0.02 |
| 2 | -5.35 | 2.04 | 65.2 | 9.68 | 12.36 | 18.51 | 0.02 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.25 | 7 | 1.491 / 57.58 | element 1, asphere |
| 2 | -60.5243 | 3.3342 | air | asphere |
| 3 | 57.2526 | 3.5 | 1.6968 / 55.53 | element 2 |
| 4 | 25.9802 | 7.3721 | air |  |
| 5 | 52.7212 | 2.4998 | 1.91082 / 35.25 | element 3 |
| 6 | 18.2958 | 10.3474 | air |  |
| 7 | -51.1827 | 0.7998 | 1.6779 / 55.34 | element 4 |
| 8 | 42.1458 | 13.34 | air |  |
| 9 | 262.368 | 6.1631 | 1.834 / 37.16 | element 5 |
| 10 | -46.1876 | 1.3633 | air |  |
| 11 | 62.4199 | 2.0755 | 1.89286 / 20.36 | element 6 |
| 12 | 215.7523 | 19.7975 | air |  |
| 13 | -175.0287 | 0.8003 | 1.71736 / 29.52 | element 7 |
| 14 | 29.5175 | 10.5101 | 1.497 / 81.61 | cemented, element 8 |
| 15 | -24.9812 | 0.3008 | air |  |
| 16 | 73.1877 | 6.9755 | 1.6968 / 55.53 | element 9 |
| 17 | -29.509 | 0.8007 | 1.80518 / 25.46 | cemented, element 10 |
| 18 | 32.8448 | 8.4583 | 1.497 / 81.61 | cemented, element 11 |
| 19 | -58.2748 | 22.0183 | air |  |
| 20 | 150.3992 | 4.7 | 1.491 / 57.58 | element 12, asphere |
| 21 | -179.0927 | 12.7026 | air | asphere |
| 22 | 1199.4971 | 8.2253 | 1.92286 / 20.88 | element 13 |
| 23 | -63.0372 | 22.4528 | air |  |
| 24 | 32.9753 | 6.6604 | 1.91082 / 35.25 | element 14 |
| 25 | 61.2659 | 20.9687 | air |  |
| 26 | -66.2652 | 0.8416 | 1.51742 / 52.43 | element 15 |
| 27 | 34.6021 | d27 | air |  |
| 28 | -105.5662 | 0.801 | 1.51633 / 64.14 | element 16 |
| 29 | 52.2031 | 5.9689 | air |  |
| 30 | 275.2636 | 5.0528 | 1.804 / 46.58 | element 17 |
| 31 | -42.4432 | d31 | air |  |
| 32 | 51.6332 | 4.0647 | 1.59282 / 68.62 | element 18 |
| 33 | -103.6742 | d33 | air |  |
| 34 | 28.4045 | 6.0965 | 1.5168 / 64.2 | element 19 |
| 35 | 16.7942 | 10.8938 | air |  |
| 36 | -15.0469 | 0.8008 | 1.80518 / 25.46 | element 20 |
| 37 | -49.6173 | 3.1805 | 1.59282 / 68.62 | cemented, element 21 |
| 38 | -17.847 | 4.7162 | air |  |
| 39 | 263.3946 | 5.8253 | 1.497 / 81.61 | element 22 |
| 40 | -28.772 | 3.6282 | air |  |
| 41 | 53.7547 | 4.4221 | 1.91082 / 35.25 | element 23 |
| 42 | -460.544 | 18 | air |  |
| 43 | infinity | 25 | 1.51633 / 64.14 | element 24 |
| 44 | infinity | d44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.41727314 | 4.669754E-04 | 1.6361657E-05 | -1.0104847E-06 | 1.3071561E-08 | 3.4471561E-10 | -1.216478E-11 | 1.2927255E-14 | 4.6690553E-15 | -6.0718403E-17 | -5.6997316E-19 | 1.772247E-20 | -5.14001E-23 | -1.6130391E-24 | 1.2665671E-26 |
| 2 | -16 | 8.4661077E-04 | -1.3911943E-04 | 2.670888E-05 | -3.5617152E-06 | 3.3040664E-07 | -2.1805993E-08 | 1.0429844E-09 | -3.6571572E-11 | 9.4105103E-13 | -1.7565437E-14 | 2.313063E-16 | -2.0358965E-18 | 1.074173E-20 | -2.5675701E-23 |
| 20 | -15.999997 | -6.3733112E-05 | 4.7722164E-05 | -5.9873888E-06 | 4.871794E-07 | -9.3157555E-08 | 1.035646E-08 | -5.5251514E-10 | 7.6856375E-12 | 3.3609751E-13 | 1.664921E-14 | -2.9138558E-15 | 1.1441536E-16 | -1.6755342E-18 | 5.3951048E-21 |
| 21 | -8.79e-06 | -7.7958205E-05 | 6.910052E-05 | -2.9625159E-06 | -3.2924594E-07 | 2.9349275E-08 | -1.5510016E-09 | 8.389852E-11 | -2.7988926E-12 | 1.1573337E-14 | 2.1561646E-16 | 1.3965491E-16 | -7.0854215E-18 | 1.3092873E-19 | -9.2754041E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -5.1 | mm | 0.031 | printed | Example 16, tables 61A to 63 in text.md |
| f_2 | focal length | position 2 | -5.35 | mm | 0.032 | printed | Example 16, tables 61A to 63 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0.02 | mm | 0.15 | printed | Example 16, tables 61A to 63 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0.02 | mm | 0.15 | printed | Example 16, tables 61A to 63 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One number of this table seems to be slightly wrong: the calculated focal length is 0.5 % longer
  than printed, the image lies 0.1 mm in front of its place, and the picture is a little less sharp
  than in the other examples. Several single changes would cure it, so the table is kept as printed.
- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
