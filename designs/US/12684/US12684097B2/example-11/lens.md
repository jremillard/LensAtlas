# Wide projection lens with intermediate picture

- lens: US12684097B2/example-11
- source: US12684097B2
- example: Example 11, tables 41A to 43 in text.md
- type: projection lens
- elements: 23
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

| position | focal length | F-number | half field (deg) | d31 | d33 | d41 | d45 |
|---|---|---|---|---|---|---|---|
| 1 | -7.41 | 1.91 | 61.2 | 36.28 | 7.18 | 22.29 | 0.2043 |
| 2 | -8.16 | 1.95 | 58.9 | 29.68 | 9.33 | 26.75 | 0.2043 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.7258 | 6.0009 | 1.53158 / 55.08 | element 1, asphere |
| 2 | -47.1762 | 8.3 | air | asphere |
| 3 | 75.79 | 1.6991 | 1.71299 / 53.87 | element 2 |
| 4 | 16.7656 | 10.2649 | air |  |
| 5 | -82.3123 | 8.1701 | 1.62299 / 58.16 | element 3 |
| 6 | 85.2835 | 0.1991 | air |  |
| 7 | 30.2415 | 15.0003 | 1.65412 / 39.68 | element 4 |
| 8 | -31.2079 | 0.8874 | air |  |
| 9 | -18.1442 | 6.983 | 1.84666 / 23.78 | element 5 |
| 10 | 156.6196 | 1.3572 | air |  |
| 11 | -57.8974 | 5.3816 | 1.58913 / 61.13 | element 6 |
| 12 | -20.3446 | 0.1991 | air |  |
| 13 | 57.461 | 8.1936 | 1.497 / 81.61 | element 7 |
| 14 | -30.0735 | 0.805 | air |  |
| 15 | 74.9371 | 10.872 | 1.43875 / 94.66 | element 8 |
| 16 | -25.4956 | 1.3504 | 1.84666 / 23.78 | cemented, element 9 |
| 17 | -63.6004 | 18.1142 | air |  |
| 18 | 61.0765 | 7.4925 | 1.84666 / 23.78 | element 10 |
| 19 | -198.9142 | 0.201 | air |  |
| 20 | 23.5949 | 7.6071 | 1.834 / 37.21 | element 11 |
| 21 | 40.4314 | 4.8309 | air |  |
| 22 | -368.0565 | 1.7004 | 1.84666 / 23.78 | element 12 |
| 23 | 34.6824 | 15.2071 | air |  |
| 24 | -21.4404 | 5.6183 | 1.58913 / 61.13 | element 13 |
| 25 | 10809.9889 | 4.1602 | air |  |
| 26 | -52.0731 | 14.9999 | 1.84666 / 23.78 | element 14 |
| 27 | -32.6922 | 0.2009 | air |  |
| 28 | 59.2368 | 10.2562 | 1.83481 / 42.72 | element 15 |
| 29 | -268.3886 | 9.505 | air |  |
| 30 | 40.1723 | 4.9997 | 1.84666 / 23.78 | element 16 |
| 31 | 27.9147 | d31 | air |  |
| 32 | 42.928 | 4.0034 | 1.8 / 29.84 | element 17 |
| 33 | -7562.5394 | d33 | air |  |
| 34 | 28.2414 | 1.8504 | 1.84666 / 23.78 | element 18 |
| 35 | 19.5348 | 8.6297 | air |  |
| 36 | -20.902 | 3.4533 | 1.84666 / 23.78 | element 19 |
| 37 | 90.082 | 0.1475 | air |  |
| 38 | 105.6812 | 6.0633 | 1.497 / 81.61 | element 20 |
| 39 | -25.6134 | 0.2 | air |  |
| 40 | 84.9085 | 7.6112 | 1.497 / 81.61 | element 21 |
| 41 | -31.8299 | d41 | air |  |
| 42 | 86.1896 | 4.7291 | 1.89286 / 20.36 | element 22 |
| 43 | -170.7689 | 16.995 | air |  |
| 44 | infinity | 39.605 | 1.5168 / 64.2 | element 23 |
| 45 | infinity | d45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.902261565 | -6.9289621E-04 | 3.1438137E-04 | -1.9236046E-05 | 8.7611141E-09 | 5.0395159E-08 | -1.7544372E-09 | -4.0610986E-11 | 3.6005752E-12 | -2.4666214E-14 | -3.1458542E-15 | 6.6412821E-17 | 1.2161924E-18 | -4.7849482E-20 | -5.482774E-23 | 1.5596577E-23 | -9.6121827E-26 | -1.9744372E-27 | 2.0322306E-29 |
| 2 | 0.4139603 | -4.7043161E-04 | 2.2382019E-04 | -8.1620931E-06 | -5.8995902E-07 | 5.1153437E-08 | -3.2721031E-10 | -8.7788497E-11 | 2.435325E-12 | 6.6672038E-14 | -3.6784656E-15 | -1.3747543E-18 | 2.4793391E-18 | -2.7247247E-20 | -7.6270198E-22 | 1.5811217E-23 | 4.1038804E-26 | -2.8071111E-27 | 1.6901228E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -7.41 | mm | 0.022 | printed | Example 11, tables 41A to 43 in text.md |
| f_2 | focal length | position 2 | -8.16 | mm | 0.024 | printed | Example 11, tables 41A to 43 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0.2043 | mm | 0.07 | printed | Example 11, tables 41A to 43 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0.2043 | mm | 0.07 | printed | Example 11, tables 41A to 43 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
