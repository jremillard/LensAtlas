# Projection zoom lens, 60 degrees half field, f/1.9

- lens: US12560784B2/embodiment-1
- source: US12560784B2
- example: Embodiment 1, tables from 1 in text.md
- type: projection lens
- elements: 20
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
- Stop: surface 16.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | half field (deg) | d2 | d6 | d9 | d12 | d15 | d19 | d35 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.54 | 10900 | 60.6 | 25.079 | 29.441 | 1.734 | 5.512 | 6.804 | 5.399 | 15.068 |
| 2 | 8.14 | 10900 | 58.9 | 24.082 | 28.082 | 3.099 | 4.791 | 10.582 | 3.333 | 15.068 |
| 3 | 7.5248 | 1450 | 60.6 | 25.436 | 29.51 | 1.308 | 5.512 | 6.804 | 5.399 | 15.068 |
| 4 | 8.1287 | 1450 | 58.9 | 24.453 | 28.154 | 2.656 | 4.791 | 10.582 | 3.333 | 15.068 |
| 5 | 7.5302 | 1000 | 60.6 | 25.194 | 29.54 | 1.52 | 5.512 | 6.804 | 5.399 | 15.068 |
| 6 | 8.1235 | 1000 | 58.9 | 24.609 | 28.189 | 2.465 | 4.791 | 10.582 | 3.333 | 15.068 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.57 | 5 | 1.53116 / 56.04 | element 1, asphere |
| 2 | -69.927 | d2 | air | asphere |
| 3 | 81.356 | 3 | 1.83481 / 42.72 | element 2 |
| 4 | 22.69 | 10.537 | air |  |
| 5 | 458.537 | 2 | 1.83481 / 42.72 | element 3 |
| 6 | 26.354 | d6 | air |  |
| 7 | 135.736 | 1.5 | 1.72916 / 54.68 | element 4 |
| 8 | 27.825 | 9.5 | 1.71736 / 29.52 | cemented, element 5 |
| 9 | -60.798 | d9 | air |  |
| 10 | 81.675 | 7.5 | 1.80809 / 22.76 | element 6 |
| 11 | -25.447 | 1.5 | 1.98612 / 16.48 | cemented, element 7 |
| 12 | 50.481 | d12 | air |  |
| 13 | 51.59 | 1.4 | 1.7725 / 49.6 | element 8 |
| 14 | 24.731 | 8.5 | 1.6727 / 32.1 | cemented, element 9 |
| 15 | -35.296 | d15 | air |  |
| 16 | infinity | 1.531 | air | stop |
| 17 | -85.133 | 2.5 | 1.8515 / 40.78 | element 10 |
| 18 | 19.584 | 4.147 | 1.86966 / 20.02 | cemented, element 11 |
| 19 | 173.628 | d19 | air |  |
| 20 | -356.258 | 1.5 | 1.88202 / 37.22 | element 12, asphere |
| 21 | 48.253 | 0.1 | air | asphere |
| 22 | 30.697 | 9 | 1.72825 / 28.46 | element 13 |
| 23 | -25 | 1.5 | 1.90043 / 37.37 | cemented, element 14 |
| 24 | 29.537 | 8.66 | 1.48749 / 70.24 | cemented, element 15 |
| 25 | -27.531 | 0.1 | air |  |
| 26 | -78.802 | 1.2 | 2.00069 / 25.46 | element 16 |
| 27 | 57.829 | 8.6 | 1.48749 / 70.24 | cemented, element 17 |
| 28 | -32.323 | 0.2 | air |  |
| 29 | 106.054 | 1.2 | 2.001 / 29.13 | element 18 |
| 30 | 38.114 | 8.729 | 1.497 / 81.54 | cemented, element 19 |
| 31 | -62.282 | 0.2 | air |  |
| 32 | 74.967 | 11 | 1.497 / 81.54 | element 20 |
| 33 | -35.71 | 2 | air |  |
| 34 | infinity | 39.6 | 1.5168 / 64.2 | plane plate |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -10.37 | 2.73781E-04 | -2.15742E-06 | 8.79876E-08 | -4.03014E-09 | 6.94823E-11 | -1.34611E-12 | 3.83047E-14 | -1.7663E-16 | -1.68383E-17 | 3.88736E-19 | -3.41429E-21 | 1.11872E-23 | 0 |
| 2 | -100 | 1.9829E-04 | 8.09194E-06 | -6.74624E-08 | -2.39594E-09 | -7.38272E-11 | 4.31123E-12 | -1.56689E-13 | 4.09197E-15 | -5.09746E-17 | 2.11792E-19 | 2.37578E-23 | 3.02995E-24 | 0 |
| 20 | 0 | 0 | -6.19357E-05 | 0 | 2.03376E-07 | 0 | -3.62824E-10 | 0 | -1.28903E-12 | 0 | 7.52849E-15 | 0 | 5.08437E-27 | 1.94873E-30 |
| 21 | -11.533 | 0 | -3.73218E-05 | 0 | 2.29999E-07 | 0 | -7.47999E-10 | 0 | 1.36328E-12 | 0 | -2.42971E-16 | 0 | -5.15036E-21 | 1.88458E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.54 | mm | 0.023 | printed | Embodiment 1, tables from 1 in text.md |
| f_2 | focal length | position 2 | 8.14 | mm | 0.024 | printed | Embodiment 1, tables from 1 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 15.068 | mm | 0.12 | printed | Embodiment 1, tables from 1 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 15.068 | mm | 0.12 | printed | Embodiment 1, tables from 1 in text.md |
| image_3 | distance of the image from the last surface | position 3 | 15.068 | mm | 0.12 | printed | Embodiment 1, tables from 1 in text.md |
| image_4 | distance of the image from the last surface | position 4 | 15.068 | mm | 0.12 | printed | Embodiment 1, tables from 1 in text.md |
| image_5 | distance of the image from the last surface | position 5 | 15.068 | mm | 0.12 | printed | Embodiment 1, tables from 1 in text.md |
| image_6 | distance of the image from the last surface | position 6 | 15.068 | mm | 0.12 | printed | Embodiment 1, tables from 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are wide and tele at screen distances of 10900, 1450, 1000 mm, as printed.
- The printed focal lengths belong to the first screen distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
