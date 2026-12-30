# Wide projection lens with intermediate picture

- lens: US12684097B2/example-2
- source: US12684097B2
- example: Example 2, tables 5A to 7 in text.md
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

| position | focal length | F-number | half field (deg) | d31 | d33 | d39 | d45 |
|---|---|---|---|---|---|---|---|
| 1 | -7.7 | 1.93 | 67.4 | 9.27 | 21.76 | 39.29 | 0.3946 |
| 2 | -8.09 | 1.9 | 66.5 | 1.38 | 27.84 | 41.09 | 0.3946 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.886 | 5.5702 | 1.53097 / 55.61 | element 1, asphere |
| 2 | -56.9468 | 10.2053 | air | asphere |
| 3 | 98.3142 | 2 | 1.91082 / 35.25 | element 2 |
| 4 | 28.4466 | 8.9437 | air |  |
| 5 | 52.6482 | 1.4991 | 1.804 / 46.53 | element 3 |
| 6 | 24.1203 | 23.2346 | air |  |
| 7 | -38.5934 | 3.356 | 1.7888 / 28.43 | element 4 |
| 8 | -34.1964 | 5.4312 | air |  |
| 9 | -30.2654 | 5.3041 | 1.71299 / 53.87 | element 5 |
| 10 | -44.7374 | 8.0582 | air |  |
| 11 | -33.4157 | 4.8131 | 1.62299 / 58.16 | element 6 |
| 12 | -30.4033 | 0.5 | air |  |
| 13 | 166.2165 | 5.0987 | 1.80809 / 22.76 | element 7 |
| 14 | -186.2549 | 56.9998 | air |  |
| 15 | 74.5623 | 12.9644 | 1.497 / 81.61 | element 8 |
| 16 | -86.1979 | 4.1848 | air |  |
| 17 | 80.334 | 16.0091 | 1.60311 / 60.64 | element 9 |
| 18 | -47.8241 | 1.3991 | 1.84666 / 23.78 | cemented, element 10 |
| 19 | 39.1822 | 12.6858 | 1.497 / 81.61 | cemented, element 11 |
| 20 | -285.7885 | 11.3737 | air |  |
| 21 | -301.8152 | 8 | 1.51633 / 64.06 | element 12, asphere |
| 22 | -54.7402 | 27.8739 | air | asphere |
| 23 | 125.2689 | 6.9328 | 1.80518 / 25.46 | element 13 |
| 24 | 3422.6022 | 128.3949 | air |  |
| 25 | 182.7577 | 12.5658 | 1.804 / 46.53 | element 14 |
| 26 | -158.4222 | 19.3288 | air |  |
| 27 | -61.0117 | 3.7407 | 1.5927 / 35.31 | element 15 |
| 28 | 705.2417 | 17.0009 | 1.72916 / 54.68 | cemented, element 16 |
| 29 | -75.0445 | 72.7784 | air |  |
| 30 | -53.228 | 1.466 | 1.8061 / 40.93 | element 17 |
| 31 | -89.8345 | d31 | air |  |
| 32 | 299.2987 | 3.8724 | 1.60311 / 60.64 | element 18 |
| 33 | -158.0286 | d33 | air |  |
| 34 | -59.9047 | 0.9991 | 1.7888 / 28.43 | element 19 |
| 35 | 83.2149 | 0.1909 | air |  |
| 36 | 90.2195 | 7.0935 | 1.59522 / 67.73 | element 20 |
| 37 | -91.8303 | 1.305 | air |  |
| 38 | 95.8432 | 8.4751 | 1.497 / 81.61 | element 21 |
| 39 | -83.067 | d39 | air |  |
| 40 | 95.7179 | 3.2588 | 1.59282 / 68.62 | element 22 |
| 41 | 117.6176 | 0.2008 | air |  |
| 42 | 74.2587 | 6.698 | 1.94595 / 17.98 | element 23 |
| 43 | 420.1185 | 21 | air |  |
| 44 | infinity | 42.8 | 1.51633 / 64.14 | element 24 |
| 45 | infinity | d45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.82924789 | -3.8153987E-04 | 1.3465999E-04 | -5.0684148E-06 | -7.061371E-08 | 9.3237631E-09 | -1.2562037E-10 | -6.8698776E-12 | 2.211438E-13 | 1.3070004E-15 | -1.3784709E-16 | 9.7896493E-19 | 3.9771896E-20 | -6.2716629E-22 | -4.1649483E-24 | 1.3710921E-25 | -2.8805427E-28 | -1.0775755E-29 | 6.7148903E-32 |
| 2 | -0.20243344 | -4.882579E-05 | 5.2896844E-05 | 9.9287262E-07 | -1.9935844E-07 | 2.2986565E-09 | 2.4802861E-10 | -5.3778981E-12 | -1.843509E-13 | 5.8854176E-15 | 6.1704474E-17 | -3.2560277E-18 | -3.5000977E-21 | 1.0137645E-21 | -4.3432887E-24 | -1.6140103E-25 | 1.1963454E-27 | 1.0678355E-29 | -1.0165133E-31 |
| 21 | 0 | -1.1598454E-04 | 3.2549669E-05 | -1.9853532E-06 | -9.2997676E-08 | 2.0326143E-08 | -9.0016017E-10 | -1.4954023E-11 | 1.9771394E-12 | 2.7546304E-15 | -3.1304255E-15 | 2.9676991E-17 | 2.6517736E-18 | -3.4029971E-20 | -1.3411314E-21 | 1.6488168E-23 | 3.5874312E-25 | -2.5873086E-27 | -4.7242037E-29 |
| 22 | 0 | 4.7565174E-06 | 9.9010938E-06 | 1.5021564E-06 | -2.163316E-07 | 9.1538231E-09 | 3.1044465E-10 | -4.0121701E-11 | 4.82428E-13 | 6.6238921E-14 | -1.9426496E-15 | -5.4087361E-17 | 2.4191194E-18 | 2.2055948E-20 | -1.5014651E-21 | -3.8076285E-24 | 4.7317502E-25 | 1.1999775E-28 | -6.0816402E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -7.7 | mm | 0.023 | printed | Example 2, tables 5A to 7 in text.md |
| f_2 | focal length | position 2 | -8.09 | mm | 0.024 | printed | Example 2, tables 5A to 7 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0.3946 | mm | 0.07 | printed | Example 2, tables 5A to 7 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0.3946 | mm | 0.07 | printed | Example 2, tables 5A to 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
