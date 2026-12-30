# Wide projection lens with intermediate picture

- lens: US12684097B2/example-12
- source: US12684097B2
- example: Example 12, tables 45A to 47 in text.md
- type: projection lens
- elements: 25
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
- Stop: surface 38.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d35 | d37 | d46 | d50 |
|---|---|---|---|---|---|---|---|
| 1 | -7.72 | 1.9 | 67.3 | 61.78 | 24.05 | 24.57 | 1.8448 |
| 2 | -8.11 | 1.93 | 66.4 | 56.47 | 25.72 | 28.21 | 1.8448 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -28.7363 | 4.7831 | 1.53158 / 55.08 | element 1, asphere |
| 2 | -61.3952 | 6.0015 | air | asphere |
| 3 | 76.6756 | 2.3008 | 1.804 / 46.58 | element 2 |
| 4 | 38.2745 | 18.3639 | air |  |
| 5 | 318.4499 | 2.0001 | 1.62299 / 58.16 | element 3 |
| 6 | 28.2362 | 8.7638 | air |  |
| 7 | 51.6778 | 8.5085 | 1.64769 / 33.79 | element 4 |
| 8 | -12309.8934 | 0.4654 | air |  |
| 9 | infinity | 45 | 1.5168 / 64.2 | element 5 |
| 10 | infinity | 1.3724 | air |  |
| 11 | -102.9471 | 6.1165 | 1.804 / 46.58 | element 6 |
| 12 | -30.4895 | 1.4315 | air |  |
| 13 | -25.9713 | 1.2998 | 1.80518 / 25.46 | element 7 |
| 14 | -1757.4901 | 3.1666 | air |  |
| 15 | -66.6462 | 7.1076 | 1.804 / 46.58 | element 8 |
| 16 | -35.35 | 0.1993 | air |  |
| 17 | 115.732 | 16.5255 | 1.497 / 81.61 | element 9 |
| 18 | -51.6615 | 0.2 | air |  |
| 19 | 119.0389 | 19.934 | 1.43875 / 94.66 | element 10 |
| 20 | -47.0312 | 1.7998 | 1.84666 / 23.78 | cemented, element 11 |
| 21 | -264.9301 | 20.5999 | air |  |
| 22 | -127.6973 | 7.7009 | 1.83481 / 42.72 | element 12 |
| 23 | -119.1408 | 20.5999 | air |  |
| 24 | 100.9714 | 18.5738 | 1.84666 / 23.78 | element 13 |
| 25 | -528.0856 | 0.2005 | air |  |
| 26 | 46.8342 | 16.4137 | 1.80518 / 25.46 | element 14 |
| 27 | 81.8036 | 17.2384 | air |  |
| 28 | -257.3541 | 2.0007 | 1.80518 / 25.46 | element 15 |
| 29 | 68.9517 | 10.7754 | air |  |
| 30 | -113.8172 | 2 | 1.80518 / 25.46 | element 16 |
| 31 | 90.1106 | 41.8599 | air |  |
| 32 | -533.8282 | 17.7386 | 1.804 / 46.58 | element 17 |
| 33 | -70.1595 | 79.9999 | air |  |
| 34 | 75.3152 | 1.9999 | 1.80518 / 25.46 | element 18 |
| 35 | 59.4587 | d35 | air |  |
| 36 | 72.1212 | 7.1528 | 1.80518 / 25.46 | element 19 |
| 37 | 825.3841 | d37 | air |  |
| 38 | infinity | 23.8733 | air | stop |
| 39 | -73.5725 | 1.2 | 1.84666 / 23.78 | element 20 |
| 40 | 66.3808 | 0.1994 | air |  |
| 41 | 54.9006 | 10.064 | 1.497 / 81.61 | element 21 |
| 42 | -47.5628 | 0.2 | air |  |
| 43 | 79.1072 | 15.1202 | 1.497 / 81.61 | element 22 |
| 44 | -35.7982 | 0.101 | air |  |
| 45 | -35.4029 | 1.2005 | 1.8061 / 33.27 | element 23 |
| 46 | -239.6832 | d46 | air |  |
| 47 | 90.4706 | 6.3202 | 1.92286 / 20.88 | element 24 |
| 48 | -374.1162 | 18.5 | air |  |
| 49 | infinity | 42.8 | 1.5168 / 64.2 | element 25 |
| 50 | infinity | d50 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.87759492 | -2.412838E-04 | 1.1576083E-04 | -4.7837274E-06 | -1.4885746E-08 | 5.9338659E-09 | -1.0813549E-10 | -2.6527974E-12 | 1.0686855E-13 | -1.6079198E-17 | -4.4261025E-17 | 4.275045E-19 | 8.6361292E-21 | -1.5699496E-22 | -5.135409E-25 | 2.4048697E-26 | -6.6797998E-29 | -1.4000061E-30 | 8.3592312E-33 |
| 2 | 0.0018467 | -1.2198494E-05 | 5.3291799E-05 | 5.7925131E-07 | -1.7824154E-07 | 2.1410757E-09 | 2.2932249E-10 | -4.8531282E-12 | -1.7798846E-13 | 5.411772E-15 | 6.7191493E-17 | -3.1829826E-18 | -6.8375975E-21 | 1.0586203E-21 | -3.8253786E-24 | -1.8372287E-25 | 1.3001778E-27 | 1.3176607E-29 | -1.236732E-31 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | -7.72 | mm | 0.023 | printed | Example 12, tables 45A to 47 in text.md |
| f_2 | focal length | position 2 | -8.11 | mm | 0.024 | printed | Example 12, tables 45A to 47 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 1.8448 | mm | 0.07 | printed | Example 12, tables 45A to 47 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 1.8448 | mm | 0.07 | printed | Example 12, tables 45A to 47 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length is negative because of the picture inside the lens. The patent prints it without
  sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
