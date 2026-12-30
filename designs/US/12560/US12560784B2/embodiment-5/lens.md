# Wide projection lens, 60.7 degrees half field, f/1.9

- lens: US12560784B2/embodiment-5
- source: US12560784B2
- example: Embodiment 5, tables from 27 in text.md
- type: projection lens
- elements: 18
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Very wide lens for a projector, telecentric toward the display. The first lens is an aspheric
plastic lens with odd and even terms. Groups move for focusing. By Seiko Epson Corporation, from the
patent "Projection system and projector".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 14.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | half field (deg) | d4 | d6 | d9 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 7.54 | 10900 | 60.7 | 13.521 | 20.881 | 2.844 | 15.128 |
| 2 | 7.5313 | 1450 | 60.7 | 13.775 | 21.359 | 2.112 | 15.128 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -29.011 | 5 | 1.5312 / 56.04 | element 1, asphere |
| 2 | -70.875 | 17.779 | air | asphere |
| 3 | 48.497 | 2.2 | 1.7292 / 54.68 | element 2 |
| 4 | 25.386 | d4 | air |  |
| 5 | 242.442 | 1.8 | 2.001 / 29.13 | element 3 |
| 6 | 19.366 | d6 | air |  |
| 7 | -152.549 | 1.5 | 1.7292 / 54.68 | element 4 |
| 8 | 33.587 | 6.5 | 1.7618 / 26.52 | cemented, element 5 |
| 9 | -89.211 | d9 | air |  |
| 10 | 49.655 | 8.081 | 1.7408 / 27.79 | element 6 |
| 11 | -24.544 | 1.5 | 1.9229 / 20.88 | cemented, element 7 |
| 12 | 62.765 | 6.2 | 1.6727 / 32.1 | cemented, element 8 |
| 13 | -32.915 | 14.77 | air |  |
| 14 | infinity | 0.894 | air | stop |
| 15 | -48.8 | 1 | 1.9004 / 37.37 | element 9 |
| 16 | 14.44 | 5.384 | 1.8697 / 20.02 | cemented, element 10 |
| 17 | -64.985 | 1.3 | air |  |
| 18 | -30.756 | 1.5 | 1.9515 / 29.83 | element 11, asphere |
| 19 | -60.415 | 0.2 | air | asphere |
| 20 | 42.102 | 6 | 1.5163 / 64.14 | element 12 |
| 21 | -25 | 1.5 | 1.9004 / 37.37 | cemented, element 13 |
| 22 | 177.303 | 0.5 | air |  |
| 23 | 84.819 | 6.938 | 1.4875 / 70.24 | element 14 |
| 24 | -22.79 | 0.1 | air |  |
| 25 | -53.681 | 1.2 | 2.0007 / 25.46 | element 15 |
| 26 | 38.03 | 8.6 | 1.4875 / 70.24 | cemented, element 16 |
| 27 | -31.043 | 0.2 | air |  |
| 28 | -1132.273 | 4.603 | 1.497 / 81.54 | element 17 |
| 29 | -47.659 | 0.2 | air |  |
| 30 | 113.148 | 9.4 | 1.497 / 81.54 | element 18 |
| 31 | -34.806 | 2 | air |  |
| 32 | infinity | 39.6 | 1.5168 / 64.2 | plane plate |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -9.778 | 3.13999E-04 | -2.60295E-06 | 6.22622E-08 | -3.32841E-09 | 6.25208E-11 | -1.1869E-12 | 3.67034E-14 | -2.01958E-16 | -1.67819E-17 | 3.93865E-19 | -3.34928E-21 | 1.00736E-23 | 0 |
| 2 | -100 | 2.70566E-04 | 7.38868E-06 | -8.18659E-08 | -2.49448E-09 | -7.29705E-11 | 4.34518E-12 | -1.56396E-13 | 4.0974E-15 | -5.097E-17 | 2.11578E-19 | 1.11805E-23 | 2.56762E-24 | 0 |
| 18 | -16.228 | 0 | 4.67542E-05 | 0 | -5.58071E-07 | 0 | 1.42005E-09 | 0 | 1.86501E-12 | 0 | -2.59878E-14 | 0 | 2.76945E-17 | 3.10888E-20 |
| 19 | 0 | 0 | 1.19021E-04 | 0 | -7.83004E-07 | 0 | 1.86419E-09 | 0 | 5.5255E-12 | 0 | -3.4353E-14 | 0 | -1.43094E-17 | -2.04785E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.54 | mm | 0.023 | printed | Embodiment 5, tables from 27 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 15.128 | mm | 0.12 | printed | Embodiment 5, tables from 27 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 15.128 | mm | 0.12 | printed | Embodiment 5, tables from 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are focused at screen distances of 10900, 1450 mm, as printed.
- Misprints corrected: spaces 6 and 9 at the first screen distance are printed 20.844 and 2.847. The
  sister patent US12650582B2 prints 20.881 and 2.844; only with these is the lens as long as at the
  second distance, and the picture falls on the printed place.
- The printed focal lengths belong to the first screen distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
