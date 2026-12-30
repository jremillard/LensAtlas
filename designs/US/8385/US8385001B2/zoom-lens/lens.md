# Projection zoom lens, 11 elements in five groups

- lens: US8385001B2/zoom-lens
- source: US8385001B2
- example: Tables 1 to 3 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Zoom lens for projectors in five groups, the last one fixed, with three plastic aspheric lenses, a
prism and glass plates in front of the display. By Hong Fu Jin Precision Industry (ShenZhen) Co.,
Ltd., from the patent "Zoom projection lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the text. No expected value depends on it. Use F/2.5 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d4 | d10 | d12 | d19 | d32 |
|---|---|---|---|---|---|---|
| 1 | 18.68 | 17.975 | 14.55 | 0.25993 | 0.25993 | 0 |
| 2 | 24.28 | 10.509 | 10.414 | 6.259 | 5.247 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.027 | 1.494 | 1.487 / 70.441 | element 1 |
| 2 | 14.42 | 9.644 | air |  |
| 3 | -75.209 | 1.9056 | 1.531 / 55.753 | element 2, asphere |
| 4 | 31.65 | d4 | air | asphere |
| 5 | 67.429 | 3.967 | 1.632 / 23.239 | element 3, asphere |
| 6 | -76.91 | 0.1309 | air | asphere |
| 7 | 51.84 | 4.702 | 1.7432 / 49.221 | element 4 |
| 8 | -36.46 | 1.099 | 1.846 / 23.784 | cemented, element 5 |
| 9 | -155.83 | 2.935 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 35.026 | 3.44 | 1.487 / 70.44 | element 6 |
| 12 | -95.85 | d12 | air |  |
| 13 | 80.265 | 0.872 | 1.632 / 23.23 | element 7, asphere |
| 14 | 28.68 | 5.95 | air | asphere |
| 15 | -12.351 | 1.097 | 1.846 / 23.78 | element 8 |
| 16 | 36.053 | 6.42 | 1.487 / 70.441 | cemented, element 9 |
| 17 | -16.605 | 0.1309 | air |  |
| 18 | 222.485 | 4.526 | 1.846 / 23.78 | element 10 |
| 19 | -32.524 | d19 | air |  |
| 20 | 116.62 | 4.19 | 1.6204 / 60.343 | element 11 |
| 21 | -51.458 | 3.85 | air |  |
| 22 | infinity | 21 | 1.5168 / 64.16 | plane plate |
| 23 | infinity | 1.24 | air |  |
| 24 | infinity | 0.55 | 1.458 / 67.82 | plane plate |
| 25 | infinity | 0.215 | 1.51 / 68 | cemented |
| 26 | infinity | 1.9 | air |  |
| 27 | infinity | 0.5 | 1.458 / 67.82 | plane plate |
| 28 | infinity | 0.2 | 1.51 / 68 | cemented |
| 29 | infinity | 3.087 | air |  |
| 30 | infinity | 0.7 | 1.458 / 67.82 | plane plate |
| 31 | infinity | 1.2 | 1.51 / 68 | cemented |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.47728E-08 | -2.4019E-08 | 1.32518E-10 | -9.73536E-13 | 0 |
| 4 | -7.971 | 7.25628E-06 | -1.13482E-07 | 2.28143E-10 | -1.24683E-12 | 0 |
| 5 | 0 | -4.37631E-06 | -9.8747E-09 | 1.133E-10 | 0 | 0 |
| 6 | 0 | -1.89894E-06 | -1.33585E-08 | 1.15711E-10 | 0 | 0 |
| 13 | -0.569381 | 2.10814E-04 | -3.90837E-06 | 6.82785E-08 | -6.68693E-10 | 3.27002E-12 |
| 14 | 8.9571 | 1.68745E-04 | -4.51479E-06 | 6.82208E-08 | -6.82592E-10 | 2.59674E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.68 | mm | 0.24 | printed | Tables 1 to 3 in text.md |
| f_2 | focal length | position 2 | 24.28 | mm | 0.32 | printed | Tables 1 to 3 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 0 | mm | 0.35 | printed | Tables 1 to 3 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 0 | mm | 0.35 | printed | Tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the index 1.846 (Abbe number 23.784) is printed in the line of surface 9,
  behind the cemented lens. It belongs to surface 8, the lens of 1.099 thickness. As printed the
  focal length would be 21.4 mm; with the glass in line 8 it follows at both positions.
- The patent prints most indices with three decimals. With the catalog values 1.48749 and 1.84666
  the image moves closer to the printed place, the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
