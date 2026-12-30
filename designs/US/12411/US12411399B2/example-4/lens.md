# Projection system with a curved mirror, 15 lenses, f/2

- lens: US12411399B2/example-4
- source: US12411399B2
- example: Example 4, in text.md
- type: projection lens
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- f_number: 2
- numerical_aperture: 0.25
- wavelength_um: 0.5876
- reading: AI

## Description

A projector lens for a screen very close to the projector, by Seiko Epson, from the patent
"Projection system and projector". 15 lenses make a real image of the display inside. A curved
mirror behind them enlarges it on the screen, about 100 to 168 times. 13 surfaces are aspheric. All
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
- Numerical aperture at the object 0.25.
- Fields, object height in mm as (x, y): (0, 3.9), (0, 7.8), (0, 11.7).
- Image: the screen, at the last thickness.

| position | d19 | d21 | d24 | d26 | d33 |
|---|---|---|---|---|---|
| 1 | 26.8792 | 1.4097 | 2.15 | 10.4814 | -376 |
| 2 | 27.0101 | 0.7506 | 2.6303 | 10.5279 | -295 |
| 3 | 26.6608 | 2.2492 | 1.5624 | 10.4465 | -519 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 23.925 | 1.51633 / 64.14 | plane plate |
| 2 | sphere | infinity | 0 | air |  |
| 3 | sphere | 20.7308 | 7.6535 | 1.497 / 81.54 |  |
| 4 | sphere | -160.5725 | 0.1403 | air |  |
| 5 | sphere | 19.8009 | 3.453 | 1.48749 / 70.24 |  |
| 6 | sphere | 42.1883 | 0 | air |  |
| 7 | sphere | infinity | 0.1846 | air |  |
| 8 | sphere | 26.7793 | 5.8661 | 1.51633 / 64.14 |  |
| 9 | sphere | -23.4816 | 0.7 | 1.90366 / 31.32 |  |
| 10 | sphere | 23.8348 | 0.2 | air |  |
| 11 | even asphere | 14.1866 | 3.5452 | 1.58913 / 61.15 |  |
| 12 | even asphere | 23.2921 | 8.5134 | air |  |
| 13 | sphere | 33.2276 | 4.4787 | 1.48749 / 70.24 |  |
| 14 | sphere | -16.5041 | 0 | air |  |
| 15 | sphere | infinity | 0.1 | air | stop |
| 16 | sphere | 846.5448 | 2.2054 | 1.84666 / 23.78 |  |
| 17 | sphere | -40.447 | 0.2313 | air |  |
| 18 | even asphere | -25.5044 | 3.6042 | 1.7432 / 49.29 |  |
| 19 | even asphere | 59.3482 | d19 | air |  |
| 20 | sphere | -437.3885 | 6 | 1.64769 / 33.79 |  |
| 21 | sphere | -37.6532 | d21 | air |  |
| 22 | sphere | 31.8187 | 11.5532 | 1.58144 / 40.75 |  |
| 23 | sphere | -47.9275 | 1.3832 | 1.80518 / 25.42 |  |
| 24 | sphere | 49.3856 | d24 | air |  |
| 25 | even asphere | -177.2317 | 2 | 1.53116 / 56.0 |  |
| 26 | even asphere | 22.7112 | d26 | air |  |
| 27 | even asphere | 179.6432 | 5 | 1.53116 / 56.0 |  |
| 28 | even asphere | 27.1594 | 35.4677 | air |  |
| 29 | even asphere | -32.393 | 3 | 1.53116 / 56.0 |  |
| 30 | even asphere | -30.4878 | -3 | mirror |  |
| 31 | even asphere | -32.393 | -41.1512 | air |  |
| 32 | even asphere | 39.4467 | -5 | 1.53116 / 56.0 |  |
| 33 | even asphere | 38.8749 | d33 | air |  |
| 34 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0.52162588 | -2.90353E-05 | -2.33563E-07 | -7.08031E-09 | 0 | 0 | 0 | 0 |
| 12 | 4.313809097 | 1.01864E-04 | -3.97479E-08 | -1.14146E-08 | 2.69207E-11 | 0 | 0 | 0 |
| 18 | -1 | 9.38265E-05 | -1.24711E-06 | 5.72359E-09 | 0 | 0 | 0 | 0 |
| 19 | -90 | 1.86743E-04 | -1.68413E-06 | 9.1528E-09 | 0 | 0 | 0 | 0 |
| 25 | 0 | 7.96862E-05 | -3.07379E-07 | 6.58543E-10 | -4.83689E-13 | 0 | 0 | 0 |
| 26 | 0 | -2.58626E-08 | -1.92895E-07 | 2.75182E-10 | -1.7313E-15 | 0 | 0 | 0 |
| 27 | 89.447202 | -6.20694E-05 | 4.44832E-07 | -2.3633E-09 | 5.49541E-12 | -4.88375E-15 | 0 | 0 |
| 28 | 0 | -1.51197E-04 | 9.77046E-07 | -4.4746E-09 | 1.16337E-11 | -1.62518E-14 | 9.38335E-18 | 0 |
| 29 | -1.026766 | 9.61441E-06 | -4.77776E-08 | 1.03751E-10 | -1.17673E-13 | 6.81981E-17 | -1.5532E-20 | 0 |
| 30 | -1 | 5.12974E-06 | -1.81978E-08 | 2.96797E-11 | -2.63402E-14 | 1.12362E-17 | -1.48819E-21 | 0 |
| 31 | -1.026766 | 9.61441E-06 | -4.77776E-08 | 1.03751E-10 | -1.17673E-13 | 6.81981E-17 | -1.5532E-20 | 0 |
| 32 | -0.081546 | -1.83922E-05 | 8.40433E-08 | -1.91747E-10 | 2.17884E-13 | -5.07382E-17 | -7.93912E-20 | 4.02973E-23 |
| 33 | -0.61836 | -1.8396E-05 | 3.72462E-08 | -5.13686E-11 | 5.06109E-14 | -3.06209E-17 | 1.04462E-20 | -1.62167E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_height_1 | height on the screen | ray from the edge of the display, position 1 | 1463 | mm | 12 | printed | Table 17 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is listed from the display to the screen, as in the patent.
- The patent names the glasses by maker and type. Index and Abbe number are those of the catalogs
  (Ohara, Hoya; Z-E48R is a plastic, 1.53116).
- In the aspheric table some values of surfaces 12, 18 and 19 stand in the wrong columns. As printed
  the picture is blurred by more than 100 mm on the screen. Of all 2304 orders of the values of A6,
  A8 and A10 only one is sharp, over the whole field and at all three distances; it is used here.
  Printed: A6 -1.24711e-06, -3.97479e-08, -1.68413e-06; A8 5.72359e-09, 9.15280e-09, -1.14146e-08
  for surfaces 12, 18, 19. The table also prints the radius of surface 18 without its minus sign.
- Some rows of the aspheric table have fewer numbers than surfaces, and the text does not show the
  empty cells. The values were given to the surfaces where the picture is sharp over the whole
  field: A10 at surface 12, A12 at surface 27, A12 at surface 28, A14 at surface 28, A16 at surface
  32, A16 at surface 33. All other placings were tried and are clearly blurred.
- The focal length is not printed. The table gives 3.28 mm.
- Stop: the table marks surface 15 with the number 51, which the text gives to the diaphragm.
  Surface 7 is a flat dummy face. With the stop at surface 15 the main rays of the whole field reach
  the screen and the picture is sharp; with it at surface 7 the outer half of the field is lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
