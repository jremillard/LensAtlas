# Wide projection lens with intermediate picture

- lens: US12684097B2/example-6
- source: US12684097B2
- example: Example 6, tables 21A to 23 in text.md
- type: projection lens
- elements: 28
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

| position | focal length | F-number | half field (deg) | d26 | d29 | d45 | d52 |
|---|---|---|---|---|---|---|---|
| 1 | -5.01 | 2.4 | 68.6 | 97.5 | 6.78 | 2 | 0.0264 |
| 2 | -5.51 | 2.4 | 66.7 | 91.6 | 8.67 | 6.02 | 0.0264 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.5278 | 5.6 | 1.53158 / 55.08 | element 1, asphere |
| 2 | -403.8257 | 3.5954 | air | asphere |
| 3 | 48.4465 | 1.8 | 1.7725 / 49.62 | element 2 |
| 4 | 23.3214 | 5.1653 | air |  |
| 5 | 35.1492 | 1.25 | 1.84666 / 23.78 | element 3 |
| 6 | 18.1194 | 4.6972 | air |  |
| 7 | 31.109 | 1.1 | 1.7725 / 49.62 | element 4 |
| 8 | 14.1635 | 16.7517 | air |  |
| 9 | -19.918 | 6.8585 | 1.48749 / 70.44 | element 5 |
| 10 | -72.3758 | 0.4322 | air |  |
| 11 | -48.424 | 7.5285 | 1.51742 / 52.19 | element 6 |
| 12 | -31.0219 | 2.4325 | air |  |
| 13 | 85.3382 | 2.2644 | 1.80518 / 25.46 | element 7 |
| 14 | -385.6206 | 1.7376 | air |  |
| 15 | infinity | 11.4429 | 1.77249 / 49.58 | element 8 |
| 16 | -57.8548 | 42.5973 | air |  |
| 17 | 56.5788 | 10.2174 | 1.497 / 81.61 | element 9 |
| 18 | -29.6689 | 1.3 | 1.84666 / 23.78 | cemented, element 10 |
| 19 | -104.1687 | 3.6008 | air |  |
| 20 | infinity | 1.25 | 1.84666 / 23.78 | element 11 |
| 21 | 28.8421 | 15.4487 | 1.59282 / 68.62 | cemented, element 12 |
| 22 | -40.8593 | 1.8707 | air |  |
| 23 | -56.423 | 4 | 1.51633 / 64.06 | element 13, asphere |
| 24 | -41.2883 | 30.3603 | air | asphere |
| 25 | 76.2537 | 7.3601 | 1.92286 / 20.88 | element 14 |
| 26 | -1280.4171 | d26 | air |  |
| 27 | 65.5218 | 1.01 | 1.89286 / 20.36 | element 15 |
| 28 | 21.8197 | 7.9926 | 1.9011 / 27.06 | cemented, element 16 |
| 29 | -200.7593 | d29 | air |  |
| 30 | 45.117 | 0.9 | 1.91082 / 35.25 | element 17 |
| 31 | 15.9056 | 0.2474 | air |  |
| 32 | 16.4278 | 5.4679 | 1.51742 / 52.15 | element 18 |
| 33 | -530.3696 | 14.4313 | air |  |
| 34 | 71.1731 | 3.8 | 1.497 / 81.54 | element 19 |
| 35 | -24.6532 | 5.4865 | air |  |
| 36 | -33.1029 | 1.0003 | 1.80518 / 25.42 | element 20 |
| 37 | -152.9867 | 1.2245 | air |  |
| 38 | -52.6112 | 5.005 | 1.90043 / 37.37 | element 21 |
| 39 | -84.2651 | 3.6833 | air |  |
| 40 | -22.7072 | 1 | 1.90366 / 31.31 | element 22 |
| 41 | 98.1341 | 0.9799 | air |  |
| 42 | 530.7392 | 4.6533 | 1.89286 / 20.36 | element 23 |
| 43 | -33.0861 | 0.4962 | air |  |
| 44 | 88.7633 | 6.2991 | 1.497 / 81.54 | element 24 |
| 45 | -32.4165 | d45 | air |  |
| 46 | 277.7775 | 2.0046 | 1.48749 / 70.24 | element 25 |
| 47 | 134.6603 | 0.4004 | air |  |
| 48 | 162.3311 | 3.973 | 1.744 / 44.9 | element 26 |
| 49 | -77.8311 | 12.72 | air |  |
| 50 | infinity | 23 | 1.51633 / 64.14 | element 27 |
| 51 | infinity | 3 | 1.48749 / 70.44 | cemented, element 28 |
| 52 | infinity | d52 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 | A21 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.76148269 | -8.0288792E-16 | 1.0774083E-03 | -3.3224758E-04 | 5.1508443E-05 | -4.5903267E-06 | 2.264473E-07 | -3.6422752E-09 | -2.3579547E-10 | 1.5049966E-11 | -2.2829856E-13 | -8.1718235E-15 | 3.8691327E-16 | -3.240023E-18 | -1.3384878E-19 | 3.5384486E-21 | -1.2528064E-23 | -6.1779429E-25 | 9.3011614E-27 | -4.1728265E-29 |
| 2 | -1.034882007 | -3.1633119E-16 | 1.4061097E-03 | -5.1425735E-04 | 9.1283428E-05 | -8.9522989E-06 | 4.4015481E-07 | -1.0554682E-09 | -1.1001913E-09 | 5.1105509E-11 | -1.4264738E-14 | -6.9531032E-14 | 1.8799388E-15 | 1.6772189E-17 | -1.6227326E-18 | 2.0453846E-20 | 2.9929765E-22 | -9.8161254E-24 | 7.6279426E-26 | -8.0117377E-29 |
| 23 | 0 | 3.4597817E-20 | 8.0094429E-05 | -3.2886283E-06 | -1.1068367E-07 | -6.1226036E-09 | 1.790834E-09 | 1.9968105E-10 | -3.5592894E-11 | -1.5574703E-13 | 2.1454634E-13 | -5.7342871E-15 | -5.4630591E-16 | 2.6263862E-17 | 4.954651E-19 | -4.4995797E-20 | 2.1459976E-22 | 2.7668331E-23 | -4.4919234E-25 | 0 |
| 24 | 0 | -3.2877609E-20 | 7.8043502E-05 | 6.5321698E-07 | -6.9688699E-07 | 2.5466238E-08 | 5.9571614E-09 | -5.6194926E-10 | -1.210464E-11 | 3.3810511E-12 | -8.3593219E-14 | -7.4993385E-15 | 4.5359285E-16 | 8.8073304E-19 | -7.4216721E-19 | 1.8407124E-20 | 2.6644388E-22 | -1.8200182E-23 | 2.2669167E-25 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -5.01 | mm | 0.015 | printed | Example 6, tables 21A to 23 in text.md |
| f_2 | focal length | position 2 | -5.51 | mm | 0.017 | printed | Example 6, tables 21A to 23 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0.0264 | mm | 0.07 | printed | Example 6, tables 21A to 23 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0.0264 | mm | 0.07 | printed | Example 6, tables 21A to 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The terms from A21 on are printed for two surfaces only, the first two aspheric ones.
- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
