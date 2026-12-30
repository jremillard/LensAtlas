# Wide projection lens, 60.7 degrees half field, f/1.9

- lens: US12560784B2/embodiment-4
- source: US12560784B2
- example: Embodiment 4, tables from 22 in text.md
- type: projection lens
- elements: 19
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
- Stop: surface 15.
- F-number 1.9 (focal length divided by entrance pupil diameter).
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | half field (deg) | d2 | d6 | d9 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 7.54 | 10900 | 60.7 | 17.102 | 12.818 | 4.088 | 15.084 |
| 2 | 7.5242 | 1450 | 60.7 | 17.456 | 14.177 | 2.375 | 15.084 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.584 | 5 | 1.53116 / 56.04 | element 1, asphere |
| 2 | -68.772 | d2 | air | asphere |
| 3 | 55.271 | 2.5 | 1.83481 / 42.72 | element 2 |
| 4 | 26.388 | 8.742 | air |  |
| 5 | 64.368 | 2 | 1.83481 / 42.72 | element 3 |
| 6 | 19.757 | d6 | air |  |
| 7 | -56.43 | 1.5 | 1.72916 / 54.68 | element 4 |
| 8 | 25 | 12 | 1.69895 / 30.05 | cemented, element 5 |
| 9 | -51.078 | d9 | air |  |
| 10 | -118.104 | 9 | 1.80809 / 22.76 | element 6 |
| 11 | -19.044 | 1.5 | 1.98612 / 16.48 | cemented, element 7 |
| 12 | -203.334 | 4.044 | air |  |
| 13 | 243.448 | 6.345 | 1.69895 / 30.13 | element 8 |
| 14 | -33.37 | 16.326 | air |  |
| 15 | infinity | 0.894 | air | stop |
| 16 | -57.994 | 2 | 1.90043 / 37.37 | element 9 |
| 17 | 19.841 | 10.464 | 1.86966 / 20.02 | cemented, element 10 |
| 18 | -75.115 | 0.1 | air |  |
| 19 | 330.026 | 2 | 1.58913 / 61.15 | element 11, asphere |
| 20 | 29.237 | 0.5 | air | asphere |
| 21 | 25.613 | 7.782 | 1.72825 / 28.46 | element 12 |
| 22 | -25 | 1.5 | 1.90043 / 37.37 | cemented, element 13 |
| 23 | 24.71 | 8.825 | 1.48749 / 70.24 | cemented, element 14 |
| 24 | -29.949 | 0.1 | air |  |
| 25 | -52.38 | 1.2 | 2.00069 / 25.46 | element 15 |
| 26 | 44.272 | 8.6 | 1.48749 / 70.24 | cemented, element 16 |
| 27 | -27.918 | 0.2 | air |  |
| 28 | 74.624 | 1.2 | 2.001 / 29.13 | element 17 |
| 29 | 34.572 | 8.901 | 1.497 / 81.54 | cemented, element 18 |
| 30 | -56.314 | 0.2 | air |  |
| 31 | 66.262 | 11 | 1.497 / 81.54 | element 19 |
| 32 | -36.354 | 2 | air |  |
| 33 | infinity | 39.6 | 1.5168 / 64.2 | plane plate |
| 34 | infinity | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -11.401 | 2.34194E-04 | -1.13226E-06 | 8.8726E-08 | -4.0938E-09 | 6.74074E-11 | -1.32006E-12 | 3.85785E-14 | -1.78515E-16 | -1.69184E-17 | 3.87634E-19 | -3.41106E-21 | 1.1614E-23 | 0 |
| 2 | -100 | 1.30494E-04 | 7.91852E-06 | -5.09293E-08 | -2.35275E-09 | -7.44043E-11 | 4.30173E-12 | -1.56644E-13 | 4.09438E-15 | -5.09345E-17 | 2.11593E-19 | 1.84565E-23 | 2.86559E-24 | 0 |
| 19 | 0 | 0 | -1.01832E-04 | 0 | 4.154E-07 | 0 | -1.02308E-09 | 0 | -1.11338E-12 | 0 | 1.48744E-14 | 0 | 5.23764E-27 | 2.02623E-30 |
| 20 | -11.363 | 0 | -4.16004E-05 | 0 | 2.54288E-07 | 0 | -6.07846E-10 | 0 | -9.40986E-14 | 0 | 4.1217E-15 | 0 | -5.15036E-21 | 1.96665E-30 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.54 | mm | 0.023 | printed | Embodiment 4, tables from 22 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 15.084 | mm | 0.12 | printed | Embodiment 4, tables from 22 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 15.084 | mm | 0.12 | printed | Embodiment 4, tables from 22 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The positions are focused at screen distances of 10900, 1450 mm, as printed.
- The printed focal lengths belong to the first screen distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
