# Projection zoom lens, 60 degrees half field, f/1.9

- lens: US12560784B2/embodiment-2
- source: US12560784B2
- example: Embodiment 2, tables from 8 in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 6
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Very wide lens for a projector, telecentric toward the display. The first lens is an aspheric
plastic lens with odd and even terms. Several groups move for zooming and for focusing. By Seiko
Epson Corporation, from the patent "Projection system and projector".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | half field (deg) | d4 | d6 | d9 | d12 | d14 | d18 | d34 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.54 | 10900 | 60.7 | 17.061 | 22.218 | 1.811 | 3.716 | 12 | 4.529 | 15.412 |
| 2 | 8.29 | 10900 | 58.4 | 14 | 22.351 | 2.483 | 3.068 | 16.983 | 2.45 | 15.412 |
| 3 | 7.5126 | 1450 | 60.7 | 17.394 | 22.491 | 1.205 | 3.716 | 12 | 4.529 | 15.412 |
| 4 | 8.2542 | 1450 | 58.4 | 14.648 | 22.459 | 1.727 | 3.068 | 16.983 | 2.45 | 15.412 |
| 5 | 7.5017 | 1000 | 60.7 | 17.608 | 22.54 | 0.942 | 3.716 | 12 | 4.529 | 15.412 |
| 6 | 8.2369 | 1000 | 58.4 | 14.95 | 22.512 | 1.372 | 3.068 | 16.983 | 2.45 | 15.412 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.575 | 5 | 1.53116 / 56.04 | element 1, asphere |
| 2 | -71.341 | 23.233 | air | asphere |
| 3 | 91.093 | 3 | 1.83481 / 42.72 | element 2 |
| 4 | 25.642 | d4 | air |  |
| 5 | 864.103 | 2 | 1.83481 / 42.72 | element 3 |
| 6 | 26.021 | d6 | air |  |
| 7 | 270.672 | 1.6 | 1.755 / 52.32 | element 4 |
| 8 | 20.86 | 9.5 | 1.72825 / 28.46 | cemented, element 5 |
| 9 | -71.441 | d9 | air |  |
| 10 | 100.984 | 8.4 | 1.80809 / 22.76 | element 6 |
| 11 | -23.648 | 1.5 | 1.98612 / 16.48 | cemented, element 7 |
| 12 | 78.872 | d12 | air |  |
| 13 | 90.148 | 8.5 | 1.6727 / 32.1 | element 8 |
| 14 | -33.75 | d14 | air |  |
| 15 | infinity | 0.629 | air | stop |
| 16 | -117.596 | 1.2 | 1.90043 / 37.37 | element 9 |
| 17 | 21.441 | 4.313 | 1.86966 / 20.02 | cemented, element 10 |
| 18 | 310.198 | d18 | air |  |
| 19 | infinity | 2 | 1.58913 / 61.15 | element 11, asphere |
| 20 | 33.58 | 0.1 | air | asphere |
| 21 | 28.329 | 9.109 | 1.72825 / 28.46 | element 12 |
| 22 | -25 | 2 | 1.90043 / 37.37 | cemented, element 13 |
| 23 | 26.544 | 9.231 | 1.48749 / 70.24 | cemented, element 14 |
| 24 | -31.269 | 0.1 | air |  |
| 25 | -152.343 | 1.2 | 2.00069 / 25.46 | element 15 |
| 26 | 41.801 | 8.6 | 1.48749 / 70.24 | cemented, element 16 |
| 27 | -36.006 | 0.2 | air |  |
| 28 | 87.217 | 1.2 | 2.001 / 29.13 | element 17 |
| 29 | 37.711 | 8.261 | 1.497 / 81.54 | cemented, element 18 |
| 30 | -80.531 | 0.2 | air |  |
| 31 | 74.7 | 11 | 1.497 / 81.54 | element 19 |
| 32 | -34.857 | 2 | air |  |
| 33 | infinity | 39.6 | 1.5168 / 64.2 | plane plate |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -10.576 | 2.62422E-04 | -2.02997E-06 | 9.01284E-08 | -4.06408E-09 | 6.82185E-11 | -1.31834E-12 | 3.81371E-14 | -1.74852E-16 | -1.68475E-17 | 3.88227E-19 | -3.41524E-21 | 1.12637E-23 | 0 |
| 2 | -100 | 2.03518E-04 | 7.52369E-06 | -5.92772E-08 | -2.39437E-09 | -7.40732E-11 | 4.30787E-12 | -1.5673E-13 | 4.092E-15 | -5.09492E-17 | 2.11899E-19 | 2.93682E-23 | 2.88167E-24 | 0 |
| 19 | 0 | 0 | -8.91805E-05 | 0 | 3.87821E-07 | 0 | -1.13227E-09 | 0 | 1.07229E-13 | 0 | 7.40469E-15 | 0 | 5.04824E-27 | 1.95009E-30 |
| 20 | -12.934 | 0 | -3.83441E-05 | 0 | 2.88935E-07 | 0 | -1.06878E-09 | 0 | 2.08521E-12 | 0 | -1.03343E-15 | 0 | -5.15036E-21 | 1.8962E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.54 | mm | 0.023 | printed | Embodiment 2, tables from 8 in text.md |
| f_2 | focal length | position 2 | 8.29 | mm | 0.025 | printed | Embodiment 2, tables from 8 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 15.412 | mm | 0.12 | printed | Embodiment 2, tables from 8 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 15.412 | mm | 0.12 | printed | Embodiment 2, tables from 8 in text.md |
| image_3 | distance of the image from the last surface | position 3 | 15.412 | mm | 0.12 | printed | Embodiment 2, tables from 8 in text.md |
| image_4 | distance of the image from the last surface | position 4 | 15.412 | mm | 0.12 | printed | Embodiment 2, tables from 8 in text.md |
| image_5 | distance of the image from the last surface | position 5 | 15.412 | mm | 0.12 | printed | Embodiment 2, tables from 8 in text.md |
| image_6 | distance of the image from the last surface | position 6 | 15.412 | mm | 0.12 | printed | Embodiment 2, tables from 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are wide and tele at screen distances of 10900, 1450, 1000 mm, as printed.
- The printed focal lengths belong to the first screen distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
