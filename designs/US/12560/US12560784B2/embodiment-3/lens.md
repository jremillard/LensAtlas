# Projection zoom lens, 60 degrees half field, f/1.9

- lens: US12560784B2/embodiment-3
- source: US12560784B2
- example: Embodiment 3, tables from 15 in text.md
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

| position | focal length | object distance | half field (deg) | d4 | d6 | d9 | d12 | d15 | d19 | d35 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.54 | 10900 | 60.7 | 14.722 | 25.883 | 1.676 | 3.695 | 8.039 | 5.068 | 15.065 |
| 2 | 7.92 | 10900 | 59.6 | 14 | 25.166 | 2.476 | 3.481 | 10.604 | 3.356 | 15.065 |
| 3 | 7.5117 | 1450 | 60.7 | 15.209 | 26.054 | 1.018 | 3.695 | 8.039 | 5.068 | 15.065 |
| 4 | 7.8899 | 1450 | 59.6 | 14.452 | 25.335 | 1.855 | 3.481 | 10.604 | 3.356 | 15.065 |
| 5 | 7.498 | 1000 | 60.7 | 15.473 | 26.138 | 0.67 | 3.695 | 8.039 | 5.068 | 15.065 |
| 6 | 7.8746 | 1000 | 59.6 | 14.738 | 25.427 | 1.477 | 3.481 | 10.604 | 3.356 | 15.065 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31.925 | 5 | 1.53116 / 56.04 | element 1, asphere |
| 2 | -69.616 | 20.969 | air | asphere |
| 3 | 53.658 | 3 | 1.90043 / 37.37 | element 2 |
| 4 | 26.168 | d4 | air |  |
| 5 | 333.95 | 2 | 1.90043 / 37.37 | element 3 |
| 6 | 21.961 | d6 | air |  |
| 7 | -91.514 | 2 | 1.72916 / 54.68 | element 4 |
| 8 | 25.283 | 9 | 1.76182 / 26.52 | cemented, element 5 |
| 9 | -49.528 | d9 | air |  |
| 10 | 49.923 | 8 | 1.76182 / 26.52 | element 6 |
| 11 | -24.583 | 1.837 | 1.98612 / 16.48 | cemented, element 7 |
| 12 | 50.502 | d12 | air |  |
| 13 | 78.023 | 1.2 | 1.734 / 51.47 | element 8 |
| 14 | 33.567 | 9 | 1.69895 / 30.13 | cemented, element 9 |
| 15 | -32.065 | d15 | air |  |
| 16 | infinity | 2 | air | stop |
| 17 | -145.677 | 3.736 | 1.86966 / 20.02 | element 10 |
| 18 | -22.645 | 1.2 | 1.90043 / 37.37 | cemented, element 11 |
| 19 | 124.744 | d19 | air |  |
| 20 | infinity | 2 | 1.58913 / 61.15 | element 12, asphere |
| 21 | 36.202 | 0.1 | air | asphere |
| 22 | 26.378 | 10.904 | 1.74077 / 27.79 | element 13 |
| 23 | -17.927 | 2 | 1.90043 / 37.37 | cemented, element 14 |
| 24 | 28.086 | 9.258 | 1.48749 / 70.24 | cemented, element 15 |
| 25 | -25.601 | 0.1 | air |  |
| 26 | -63.03 | 1.2 | 2.00069 / 25.46 | element 16 |
| 27 | 40.834 | 8.6 | 1.48749 / 70.24 | cemented, element 17 |
| 28 | -33.235 | 0.1 | air |  |
| 29 | 71.777 | 1.2 | 2.001 / 29.13 | element 18 |
| 30 | 35.238 | 8.789 | 1.497 / 81.54 | cemented, element 19 |
| 31 | -71.773 | 0.1 | air |  |
| 32 | 69.781 | 11 | 1.497 / 81.54 | element 20 |
| 33 | -35.788 | 2 | air |  |
| 34 | infinity | 39.6 | 1.5168 / 64.2 | plane plate |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -10.28 | 2.56214E-04 | -1.65047E-06 | 8.61548E-08 | -3.95031E-09 | 6.48932E-11 | -1.34188E-12 | 3.90508E-14 | -1.69162E-16 | -1.69107E-17 | 3.86354E-19 | -3.42934E-21 | 1.16276E-23 | 0 |
| 2 | -100 | 1.72672E-04 | 8.07117E-06 | -4.31471E-08 | -2.54588E-09 | -7.82864E-11 | 4.27445E-12 | -1.56545E-13 | 4.10349E-15 | -5.0751E-17 | 2.14054E-19 | 2.32114E-23 | 1.82729E-24 | 0 |
| 20 | 0 | 0 | -6.39966E-05 | 0 | 1.96912E-07 | 0 | -8.43534E-12 | 0 | -2.66355E-12 | 0 | 6.77398E-15 | 0 | 5.00647E-27 | 1.95468E-30 |
| 21 | -11.142 | 0 | -2.44004E-05 | 0 | 1.74843E-07 | 0 | -4.82077E-10 | 0 | 1.36551E-12 | 0 | -6.4395E-15 | 0 | 3.55555E-27 | 1.91126E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.54 | mm | 0.023 | printed | Embodiment 3, tables from 15 in text.md |
| f_2 | focal length | position 2 | 7.92 | mm | 0.024 | printed | Embodiment 3, tables from 15 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 15.065 | mm | 0.12 | printed | Embodiment 3, tables from 15 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 15.065 | mm | 0.12 | printed | Embodiment 3, tables from 15 in text.md |
| image_3 | distance of the image from the last surface | position 3 | 15.065 | mm | 0.12 | printed | Embodiment 3, tables from 15 in text.md |
| image_4 | distance of the image from the last surface | position 4 | 15.065 | mm | 0.12 | printed | Embodiment 3, tables from 15 in text.md |
| image_5 | distance of the image from the last surface | position 5 | 15.065 | mm | 0.12 | printed | Embodiment 3, tables from 15 in text.md |
| image_6 | distance of the image from the last surface | position 6 | 15.065 | mm | 0.12 | printed | Embodiment 3, tables from 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are wide and tele at screen distances of 10900, 1450, 1000 mm, as printed.
- The printed focal lengths belong to the first screen distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
