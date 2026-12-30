# Projection system with a curved mirror, 14 lenses, f/2.4

- lens: US12411399B2/example-3
- source: US12411399B2
- example: Example 3, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- f_number: 2.4
- numerical_aperture: 0.2084
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projector". 14 lenses make a real image of the display inside. A curved
mirror behind them enlarges it on the screen, about 98 to 166 times. 11 surfaces are aspheric. All
faces share one axis; only one half of the field is used. The table gives 3 screen distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5.1 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.2084.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.8), (0, 11.7).
- Image: the screen, at the last thickness.

| position | d19 | d21 | d24 | d26 | d31 |
|---|---|---|---|---|---|
| 1 | 27.7058 | 0.2085 | 5.0259 | 8.2762 | -379 |
| 2 | 27.3443 | 0 | 5.2821 | 8.5655 | -297 |
| 3 | 27.9475 | 0.4035 | 4.8227 | 8.0181 | -524 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.925 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 25.3616 | 5.2165 | 1.497 / 81.54 |  |
| 4 | sphere | -160.4483 | 0.1 | air |  |
| 5 | sphere | 20.5113 | 4.3359 | 1.48749 / 70.24 |  |
| 6 | sphere | 132.0437 | 0 | air |  |
| 7 | sphere | infinity | 0.1 | air |  |
| 8 | sphere | 20.3053 | 7.3344 | 1.51633 / 64.14 |  |
| 9 | sphere | -23.1488 | 0.6 | 1.90366 / 31.32 |  |
| 10 | sphere | 13.5441 | 0.2 | air |  |
| 11 | even asphere | 10.7115 | 2.4947 | 1.58913 / 61.15 |  |
| 12 | even asphere | 21.0609 | 8.3786 | air |  |
| 13 | sphere | 34.9176 | 3.6553 | 1.48749 / 70.24 |  |
| 14 | sphere | -16.1488 | 0.0364 | air |  |
| 15 | sphere | infinity | 0.1 | air | stop |
| 16 | sphere | -371.7544 | 2.2081 | 1.84666 / 23.78 |  |
| 17 | sphere | -27.0329 | 0.1512 | air |  |
| 18 | even asphere | -23.1991 | 2.315 | 1.7432 / 49.29 |  |
| 19 | even asphere | 89.7692 | d19 | air |  |
| 20 | sphere | -64.9866 | 5.7941 | 1.64769 / 33.79 |  |
| 21 | sphere | -27.0076 | d21 | air |  |
| 22 | sphere | 43.6185 | 10.6351 | 1.58144 / 40.75 |  |
| 23 | sphere | -30.6037 | 1 | 1.80518 / 25.42 |  |
| 24 | sphere | 66.9444 | d24 | air |  |
| 25 | even asphere | -49.3948 | 6.5927 | 1.53116 / 56.0 |  |
| 26 | even asphere | 33.1964 | d26 | air |  |
| 27 | even asphere | 198.8399 | 5 | 1.53116 / 56.0 |  |
| 28 | even asphere | 41.3371 | 35.9841 | air |  |
| 29 | even asphere | -28.5883 | -41.415 | mirror |  |
| 30 | even asphere | 38.8043 | -5 | 1.53116 / 56.0 |  |
| 31 | even asphere | 39.6045 | d31 | air |  |
| 32 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0.269624 | -7.67687E-05 | -5.77986E-07 | -4.0108E-09 | 0 | 0 | 0 | 0 |
| 12 | 4.78408 | 5.05163E-05 | -3.02482E-07 | -4.23268E-09 | 5.29887E-11 | 0 | 0 | 0 |
| 18 | -1 | 1.47441E-04 | -2.3749E-06 | 1.45245E-08 | 0 | 0 | 0 | 0 |
| 19 | -90 | 2.11126E-04 | -2.24828E-06 | 1.46576E-08 | 0 | 0 | 0 | 0 |
| 25 | 0 | 6.80021E-05 | -9.65755E-08 | 7.76122E-11 | 2.18093E-14 | 0 | 0 | 0 |
| 26 | 0 | -4.70087E-05 | 1.44566E-07 | -3.72543E-10 | 4.76925E-13 | 0 | 0 | 0 |
| 27 | 90 | -6.65376E-05 | -7.25627E-09 | 6.19846E-10 | -1.085E-12 | 3.76822E-16 | 0 | 0 |
| 28 | 0 | -1.213E-04 | 4.65229E-07 | -1.09606E-09 | 1.26985E-12 | 2.28175E-16 | -1.41383E-18 | 0 |
| 29 | -1 | 3.91548E-06 | -1.20322E-08 | 2.02386E-11 | -2.19615E-14 | 1.2867E-17 | -3.20304E-21 | 0 |
| 30 | 0.47279 | -1.70359E-05 | 8.73558E-08 | -2.6145E-10 | 5.37788E-13 | -6.50975E-16 | 4.058E-19 | -9.14385E-23 |
| 31 | -0.611371609 | -2.40495E-05 | 5.12452E-08 | -6.11798E-11 | 4.728E-14 | -2.21909E-17 | 5.45183E-21 | -3.94213E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height_1 | height on the screen | ray from the edge of the display, position 1 | 1462 | mm | 12 | printed | Table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- The patent names the glasses by maker and type. Index and Abbe number are those of the catalogs
  (Ohara, Hoya; Z-E48R is a plastic, 1.53116).
- Some rows of the aspheric table have fewer numbers than surfaces, and the text does not show the
  empty cells. The values were given to the surfaces where the picture is sharp over the whole
  field: A10 at surface 12, A12 at surface 27, A12 at surface 28, A14 at surface 28, A16 at surface
  30, A16 at surface 31. All other placings were tried and are clearly blurred.
- The focal length is not printed. The table gives 3.324 mm.
- Stop: the table marks surface 15 with the number 51, which the text gives to the diaphragm.
  Surface 7 is a flat dummy face. With the stop at surface 15 the main rays of the whole field reach
  the screen and the picture is sharp; with it at surface 7 the outer half of the field is lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
