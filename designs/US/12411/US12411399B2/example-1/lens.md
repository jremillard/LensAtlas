# Projection system with a curved mirror, 18 lenses, f/1.6

- lens: US12411399B2/example-1
- source: US12411399B2
- example: Example 1, in text.md
- type: projection lens
- elements: 20
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- f_number: 1.6
- numerical_aperture: 0.3125
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projector". 18 lenses make a real image of the display inside. A curved
mirror behind them enlarges it on the screen, about 98 to 167 times. 11 surfaces are aspheric. All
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
- Numerical aperture at the object 0.3125.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.8), (0, 11.7).
- Image: the screen, at the last thickness.

| position | d19 | d24 | d29 | d31 | d33 | d36 |
|---|---|---|---|---|---|---|
| 1 | 1.1069 | 0.8042 | 6.253 | 20.9176 | 39.8875 | -283 |
| 2 | 0.8768 | 0.1 | 6.4325 | 21.6588 | 39.8713 | -217 |
| 3 | 1.2979 | 1.4634 | 6.0906 | 20.1541 | 39.9334 | -401 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.91 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 23.646 | 8.4106 | 1.497 / 81.54 |  |
| 4 | sphere | -163.6273 | 0.1 | air |  |
| 5 | sphere | 24.1479 | 5.7206 | 1.48749 / 70.24 |  |
| 6 | sphere | 113.0998 | 1 | 1.80518 / 25.42 |  |
| 7 | sphere | 34.782 | 0.1 | air |  |
| 8 | sphere | 19.4148 | 7.7264 | 1.51633 / 64.14 |  |
| 9 | sphere | -25.1932 | 0.95 | 1.90366 / 31.32 |  |
| 10 | sphere | 25.2418 | 0.2 | air |  |
| 11 | even asphere | 16.8372 | 4.4033 | 1.58913 / 61.15 |  |
| 12 | even asphere | 40.5023 | 1 | air |  |
| 13 | sphere | 19.4289 | 2.3917 | 1.48749 / 70.24 |  |
| 14 | sphere | 32.7745 | 4.0203 | air |  |
| 15 | sphere | infinity | 0.1043 | air | stop |
| 16 | sphere | 101.2882 | 3.7504 | 1.84666 / 23.78 |  |
| 17 | sphere | -22.7544 | 0.1 | air |  |
| 18 | even asphere | -21.2771 | 6 | 1.7432 / 49.29 |  |
| 19 | even asphere | 103.2802 | d19 | air |  |
| 20 | sphere | 22.9132 | 2.0346 | 1.64769 / 33.79 |  |
| 21 | sphere | 26.8895 | 14.2089 | air |  |
| 22 | sphere | 57.1566 | 5.3002 | 1.62004 / 36.26 |  |
| 23 | sphere | -129.3659 | 1 | 1.80518 / 25.42 |  |
| 24 | sphere | 677.5558 | d24 | air |  |
| 25 | sphere | 47.4289 | 9.6511 | 1.64769 / 33.79 |  |
| 26 | sphere | -46.5818 | 0.1 | air |  |
| 27 | sphere | -67.5767 | 8.1053 | 1.58144 / 40.75 |  |
| 28 | sphere | -21.6948 | 1 | 1.80518 / 25.42 |  |
| 29 | sphere | 170.7327 | d29 | air |  |
| 30 | even asphere | -24.755 | 3 | 1.53116 / 56.0 |  |
| 31 | even asphere | 101.4895 | d31 | air |  |
| 32 | even asphere | 257.2804 | 8 | 1.53116 / 56.0 |  |
| 33 | even asphere | 63.8637 | d33 | air |  |
| 34 | even asphere | -28.58 | -50.8918 | mirror |  |
| 35 | even asphere | 59.748 | -7 | 1.53116 / 56.0 |  |
| 36 | even asphere | 67.7207 | d36 | air |  |
| 37 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0.876367 | -2.95336E-06 | 5.97014E-08 | 7.38171E-11 | 0 | 0 | 0 | 0 |
| 12 | 14.0552 | 8.91728E-05 | 2.72315E-07 | -7.3467E-10 | 1.42398E-11 | 0 | 0 | 0 |
| 18 | -1 | 4.09548E-05 | -4.12331E-07 | 1.32697E-09 | 0 | 0 | 0 | 0 |
| 19 | -90 | 7.14087E-05 | -3.4149E-07 | 1.10129E-09 | 0 | 0 | 0 | 0 |
| 30 | 0 | 9.42799E-05 | -3.84902E-07 | 8.80106E-10 | -8.42504E-13 | 0 | 0 | 0 |
| 31 | 0 | 1.68772E-05 | -1.7813E-07 | 3.67946E-10 | -3.17825E-13 | 0 | 0 | 0 |
| 32 | 90 | -4.34174E-05 | 1.23752E-07 | -2.74764E-10 | 3.77647E-13 | -2.031E-16 | 0 | 0 |
| 33 | 0 | -6.79148E-05 | 1.63921E-07 | -2.83439E-10 | 2.91903E-13 | -1.17046E-16 | 6.56482E-22 | 0 |
| 34 | -1 | 3.62586E-06 | -6.05961E-09 | 7.45065E-12 | -5.45419E-15 | 2.08318E-18 | -3.40484E-22 | 0 |
| 35 | 0.21839 | 2.99552E-05 | -9.57606E-08 | 1.64656E-10 | -1.61839E-13 | 9.28635E-17 | -2.85578E-20 | 3.6161E-24 |
| 36 | -0.004229729 | 1.47026E-05 | -3.80264E-08 | 4.62847E-11 | -3.18524E-14 | 1.29283E-17 | -2.89715E-21 | 2.80551E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height_1 | height on the screen | ray from the edge of the display, position 1 | 1463 | mm | 12 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- The patent names the glasses by maker and type. Index and Abbe number are those of the catalogs
  (Ohara, Hoya; Z-E48R is a plastic, 1.53116).
- Some rows of the aspheric table have fewer numbers than surfaces, and the text does not show the
  empty cells. The values were given to the surfaces where the picture is sharp over the whole
  field: A10 at surface 12, A12 at surface 32, A12 at surface 33, A14 at surface 33, A16 at surface
  35, A16 at surface 36. All other placings were tried and are clearly blurred.
- The focal length is not printed. The table gives 2.626 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
