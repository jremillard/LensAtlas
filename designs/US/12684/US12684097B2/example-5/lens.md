# Wide projection lens with intermediate picture

- lens: US12684097B2/example-5
- source: US12684097B2
- example: Example 5, tables 17A to 19 in text.md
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

| position | focal length | F-number | half field (deg) | d26 | d29 | d45 | d51 |
|---|---|---|---|---|---|---|---|
| 1 | -5.01 | 2.4 | 68.4 | 93.65 | 7.36 | 2 | 0.0192 |
| 2 | -5.51 | 2.4 | 66.4 | 87.62 | 9.23 | 6.15 | 0.0192 |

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
| 17 | 54.5292 | 10.0189 | 1.497 / 81.61 | element 9 |
| 18 | -29.8728 | 1.3 | 1.84666 / 23.78 | cemented, element 10 |
| 19 | -100.5343 | 3.6549 | air |  |
| 20 | infinity | 1.25 | 1.84666 / 23.78 | element 11 |
| 21 | 28.8194 | 15.6261 | 1.59282 / 68.62 | cemented, element 12 |
| 22 | -40.4906 | 1.4661 | air |  |
| 23 | -52.7538 | 4 | 1.51633 / 64.06 | element 13, asphere |
| 24 | -40.4572 | 34.7477 | air | asphere |
| 25 | 76.3584 | 7.2295 | 1.92286 / 20.88 | element 14 |
| 26 | -1280.4101 | d26 | air |  |
| 27 | 66.0453 | 1.01 | 1.89286 / 20.36 | element 15 |
| 28 | 21.8691 | 8.4994 | 1.9011 / 27.06 | cemented, element 16 |
| 29 | -212.6916 | d29 | air |  |
| 30 | 45.1876 | 0.9 | 1.90366 / 31.31 | element 17 |
| 31 | 15.9063 | 0.33 | air |  |
| 32 | 16.4977 | 5.4233 | 1.51742 / 52.15 | element 18 |
| 33 | -647.6009 | 14.112 | air |  |
| 34 | 89.0841 | 3.7995 | 1.497 / 81.54 | element 19 |
| 35 | -24.9 | 5.9439 | air |  |
| 36 | -33.2021 | 1.0009 | 1.74077 / 27.79 | element 20 |
| 37 | -121.4231 | 0.5109 | air |  |
| 38 | -49.8686 | 2.7193 | 1.91082 / 35.25 | element 21 |
| 39 | -91.5106 | 3.6109 | air |  |
| 40 | -22.8521 | 1 | 1.91082 / 35.25 | element 22 |
| 41 | 99.7481 | 0.9583 | air |  |
| 42 | 938.6417 | 4.8994 | 1.89286 / 20.36 | element 23 |
| 43 | -32.2312 | 1.2883 | air |  |
| 44 | 89.5867 | 6.3552 | 1.497 / 81.54 | element 24 |
| 45 | -31.8785 | d45 | air |  |
| 46 | 138.6809 | 2.0208 | 1.59551 / 39.22 | element 25 |
| 47 | 73.5993 | 5.0608 | 1.6516 / 58.4 | cemented, element 26 |
| 48 | -83.6575 | 12.72 | air |  |
| 49 | infinity | 23 | 1.51633 / 64.14 | element 27 |
| 50 | infinity | 3 | 1.48749 / 70.44 | cemented, element 28 |
| 51 | infinity | d51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 | A21 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.76148269 | 8.6668561E-17 | 1.0869314E-03 | -3.328607E-04 | 5.1477438E-05 | -4.5867198E-06 | 2.2644783E-07 | -3.6515232E-09 | -2.356007E-10 | 1.5061986E-11 | -2.2875967E-13 | -8.179133E-15 | 3.8742477E-16 | -3.2396815E-18 | -1.341566E-19 | 3.5405412E-21 | -1.2430999E-23 | -6.1887456E-25 | 9.2885598E-27 | -4.1553851E-29 |
| 2 | -1.034882007 | 3.9705217E-16 | 1.4153363E-03 | -5.1412219E-04 | 9.1183378E-05 | -8.9528174E-06 | 4.4072206E-07 | -1.0583836E-09 | -1.1019827E-09 | 5.1126699E-11 | -1.0899484E-14 | -6.9585538E-14 | 1.8760761E-15 | 1.6846528E-17 | -1.6200683E-18 | 2.0396451E-20 | 2.9828093E-22 | -9.7923249E-24 | 7.6444757E-26 | -8.4257034E-29 |
| 23 | 0 | -1.3909136E-19 | 7.2571693E-05 | -4.8659103E-07 | -4.7751309E-07 | -1.4803374E-08 | 7.5971993E-09 | -6.3858096E-11 | -6.745708E-11 | 2.5118702E-12 | 2.7954678E-13 | -1.6580902E-14 | -5.0578383E-16 | 4.8437125E-17 | 1.1324846E-19 | -6.7254478E-20 | 7.7677596E-22 | 3.6211694E-23 | -7.1191152E-25 | 0 |
| 24 | 0 | 1.7150589E-19 | 7.1963923E-05 | 2.6761685E-06 | -8.5421436E-07 | -2.9328154E-09 | 1.0663537E-08 | -5.0532117E-10 | -5.4477668E-11 | 4.5296271E-12 | 9.1346212E-14 | -1.6291664E-14 | 1.2409289E-16 | 2.7419402E-17 | -6.0461603E-19 | -1.9033185E-20 | 6.3773461E-22 | 2.2406519E-24 | -1.5294949E-25 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -5.01 | mm | 0.015 | printed | Example 5, tables 17A to 19 in text.md |
| f_2 | focal length | position 2 | -5.51 | mm | 0.017 | printed | Example 5, tables 17A to 19 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0.0192 | mm | 0.07 | printed | Example 5, tables 17A to 19 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0.0192 | mm | 0.07 | printed | Example 5, tables 17A to 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 40 is printed 22.8521 and taken as -22.8521. As printed
  the focal length would be 2.1 mm; with the minus sign focal length and image distance follow at
  both positions.
- The terms from A21 on are printed for two surfaces only, the first two aspheric ones.
- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
