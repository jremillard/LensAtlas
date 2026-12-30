# Projection zoom lens of nine groups, 24 to 49 mm

- lens: US12754405B2/embodiment-5
- source: US12754405B2
- example: Embodiment 5, tables 51 to 53 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Zoom lens for a projector with liquid crystal displays, telecentric toward the display. Seven of its
nine groups move. The first lens is an aspheric plastic lens. By Seiko Epson Corporation, from the
patent "Projection optical system and projector".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2400 from surface 1.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d17 | d19 | d22 | d25 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 23.52 | 2.28 | 35.6 | 25.6714 | 24.3243 | 0.7474 | 8.9293 | 1.7324 | 0.8 | 1.9256 | 0.1 | 11.83 |
| 2 | 48.96 | 2.91 | 19 | 4.0119 | 0.4 | 19.151 | 1 | 1.8014 | 7.7663 | 0.1 | 30 | 11.83 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.4535 | 4 | 1.53504 / 55.711 | element 1, asphere |
| 2 | -53.548 | 0.1 | air | asphere |
| 3 | 46.0444 | 1.5 | 1.48749 / 70.236 | element 2 |
| 4 | 27.946 | 15.6877 | air |  |
| 5 | -83.8553 | 2.5 | 1.53956 / 65.476 | element 3 |
| 6 | 61.3978 | d6 | air |  |
| 7 | 75.5415 | 4 | 1.7552 / 27.58 | element 4 |
| 8 | 324.6645 | 1.9333 | air |  |
| 9 | 66.0612 | 9.8519 | 1.74792 / 36.693 | element 5 |
| 10 | -34.4357 | 1.2 | 1.73153 / 28.605 | cemented, element 6 |
| 11 | -640.599 | d11 | air |  |
| 12 | 43.4804 | 4.5597 | 1.62519 / 59.38 | element 7 |
| 13 | -1226.55 | d13 | air |  |
| 14 | infinity | 1.785 | air | stop |
| 15 | -42.8393 | 1.2 | 1.59648 / 61.622 | element 8, asphere |
| 16 | 101.4728 | 1.2 | 1.75066 / 32.612 | cemented, element 9 |
| 17 | 47.6318 | d17 | air |  |
| 18 | 504.7599 | 3.0388 | 1.62365 / 59.68 | element 10 |
| 19 | -27.029 | d19 | air |  |
| 20 | -25.1752 | 1.2 | 1.72466 / 29.34 | element 11 |
| 21 | 78.6625 | 4.7496 | 1.497 / 81.546 | cemented, element 12 |
| 22 | -31.0348 | d22 | air |  |
| 23 | -25.4327 | 1.2 | 1.73043 / 28.656 | element 13 |
| 24 | 90.2479 | 6.358 | 1.497 / 81.546 | cemented, element 14 |
| 25 | -33.2087 | d25 | air |  |
| 26 | 646.3255 | 6.3249 | 1.8081 / 22.761 | element 15 |
| 27 | -44.5524 | d27 | air |  |
| 28 | 47.7 | 6.3806 | 1.497 / 81.546 | element 16 |
| 29 | 15642.84 | 5.1 | air |  |
| 30 | infinity | 35.54 | 1.516798 / 64.1983 | plane plate |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -10.5858 | 2.629052E-05 | -4.04548E-08 | 4.769098E-11 | -3.557968E-14 | 1.530504E-17 | 0 |
| 2 | -28.8817 | 3.020054E-05 | -3.417157E-08 | 1.457474E-11 | 3.353833E-14 | -5.673105E-17 | -2.368508E-21 |
| 15 | 4.5397 | 8.022886E-06 | 6.897732E-10 | 2.218207E-10 | -9.494996E-13 | -9.108162E-26 | 3.240518E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.52 | mm | 0.071 | printed | Embodiment 5, tables 51 to 53 in text.md |
| f_2 | focal length | position 2 | 48.96 | mm | 0.15 | printed | Embodiment 5, tables 51 to 53 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 11.83 | mm | 0.6 | printed | Embodiment 5, tables 51 to 53 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 11.83 | mm | 0.6 | printed | Embodiment 5, tables 51 to 53 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 51 has a plane surface with zero thickness behind the prism (the cover of the display). It
  is left out here.
- Half fields are calculated from the printed image height of 16.85 mm.
- The calculated image lies 0.04 mm (position 1) and 0.5 mm (position 2) behind the printed place.
- The printed focal length of the fifth group (-35.00) follows as -35.15; it seems to be for green
  light near 550 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
