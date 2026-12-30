# Projection system with a curved mirror, 17 lenses, f/1.8

- lens: US12411399B2/example-2
- source: US12411399B2
- example: Example 2, in text.md
- type: projection lens
- elements: 19
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- f_number: 1.8
- numerical_aperture: 0.2778
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projector". 17 lenses make a real image of the display inside. A curved
mirror behind them enlarges it on the screen, about 87 to 145 times. 11 surfaces are aspheric. All
faces share one axis; only one half of the field is used. The table gives 3 screen distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 9.5 from surface 1.
- Stop: surface 15.
- Numerical aperture at the object 0.2778.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.9), (0, 11.8).
- Image: the screen, at the last thickness.

| position | d19 | d22 | d27 | d29 | d31 | d34 |
|---|---|---|---|---|---|---|
| 1 | 12.1167 | 1.8056 | 5.1195 | 20.8516 | 38.8253 | -287 |
| 2 | 13.2136 | 0.1 | 5.3664 | 21.221 | 38.8412 | -224 |
| 3 | 11.8202 | 2.7521 | 4.9687 | 20.3846 | 38.8165 | -403 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.91 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 23.3077 | 7.9094 | 1.497 / 81.54 |  |
| 4 | sphere | -127.0559 | 0.1 | air |  |
| 5 | sphere | 21.0056 | 5.4283 | 1.497 / 81.54 |  |
| 6 | sphere | 44.2633 | 1.2142 | 1.80518 / 25.42 |  |
| 7 | sphere | 26.7444 | 0.1 | air |  |
| 8 | sphere | 17.2046 | 7.4036 | 1.497 / 81.54 |  |
| 9 | sphere | -23.7897 | 0.75 | 1.90366 / 31.32 |  |
| 10 | sphere | 20.7471 | 0.2 | air |  |
| 11 | even asphere | 14.2713 | 4.246 | 1.58913 / 61.15 |  |
| 12 | even asphere | 32.7925 | 1 | air |  |
| 13 | sphere | 16.4731 | 2.7568 | 1.48749 / 70.24 |  |
| 14 | sphere | 23.3002 | 2.7433 | air |  |
| 15 | sphere | infinity | 0.1 | air | stop |
| 16 | sphere | 55.5146 | 3.5141 | 1.84666 / 23.78 |  |
| 17 | sphere | -20.4634 | 0.1 | air |  |
| 18 | even asphere | -18.8417 | 4.849 | 1.7432 / 49.29 |  |
| 19 | even asphere | 138.4003 | d19 | air |  |
| 20 | sphere | 77.9934 | 3.2176 | 1.58144 / 40.75 |  |
| 21 | sphere | -238.3916 | 1 | 1.80518 / 25.42 |  |
| 22 | sphere | 422.0121 | d22 | air |  |
| 23 | sphere | 35.5651 | 10.2093 | 1.64769 / 33.79 |  |
| 24 | sphere | -34.9646 | 0.7658 | air |  |
| 25 | sphere | -38.649 | 5.7518 | 1.58144 / 40.75 |  |
| 26 | sphere | -19.2778 | 1 | 1.80518 / 25.42 |  |
| 27 | sphere | 431.4628 | d27 | air |  |
| 28 | even asphere | -22.5593 | 3 | 1.53116 / 56.0 |  |
| 29 | even asphere | 111.9646 | d29 | air |  |
| 30 | even asphere | 245.8978 | 8 | 1.53116 / 56.0 |  |
| 31 | even asphere | 58.0779 | d31 | air |  |
| 32 | even asphere | -28.3812 | -46.6942 | mirror |  |
| 33 | even asphere | 33.3357 | -7 | 1.53116 / 56.0 |  |
| 34 | even asphere | 30.6616 | d34 | air |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0.861373 | -1.78411E-05 | 1.9227E-08 | 8.845E-11 | 0 | 0 | 0 | 0 |
| 12 | 12.696 | 1.08502E-04 | 3.62039E-07 | -2.2271E-09 | 4.90294E-11 | 0 | 0 | 0 |
| 18 | -1 | 6.36736E-05 | -9.07712E-07 | 3.81595E-09 | 0 | 0 | 0 | 0 |
| 19 | -90 | 9.09981E-05 | -7.42228E-07 | 3.02545E-09 | 0 | 0 | 0 | 0 |
| 28 | 0 | 1.20307E-04 | -6.19796E-07 | 1.66495E-09 | -1.73986E-12 | 0 | 0 | 0 |
| 29 | 0 | 1.83761E-05 | -2.79021E-07 | 6.93645E-10 | -6.65573E-13 | 0 | 0 | 0 |
| 30 | 90 | -5.27611E-05 | 1.51125E-07 | -3.07259E-10 | 4.39273E-13 | -2.61547E-16 | 0 | 0 |
| 31 | 0 | -8.10795E-05 | 2.09269E-07 | -3.8925E-10 | 4.46405E-13 | -1.98979E-16 | 6.56482E-22 | 0 |
| 32 | -1 | 3.57234E-06 | -6.79154E-09 | 9.60704E-12 | -7.92734E-15 | 3.36716E-18 | -6.07598E-22 | 0 |
| 33 | -0.539402 | 1.50335E-04 | -9.61493E-07 | 3.12494E-09 | -5.89295E-12 | 6.5778E-15 | -4.02279E-18 | 1.04005E-21 |
| 34 | -0.60807081 | 4.29399E-05 | -2.02768E-07 | 3.95931E-10 | -4.31475E-13 | 2.74639E-16 | -9.56386E-20 | 1.41923E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height_1 | height on the screen | ray from the edge of the display, position 1 | 1462 | mm | 12 | printed | Table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- The patent names the glasses by maker and type. Index and Abbe number are those of the catalogs
  (Ohara, Hoya; Z-E48R is a plastic, 1.53116).
- Some rows of the aspheric table have fewer numbers than surfaces, and the text does not show the
  empty cells. The values were given to the surfaces where the picture is sharp over the whole
  field: A10 at surface 12, A12 at surface 30, A12 at surface 31, A14 at surface 31, A16 at surface
  33, A16 at surface 34. All other placings were tried and are clearly blurred.
- The focal length is not printed. The table gives 3.074 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
