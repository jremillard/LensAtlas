# Projection zoom with four freeform mirrors and a movable picture, embodiment 1

- lens: US7258452B2/embodiment-1
- source: US7258452B2
- example: Tables 2 to 4 in text.md
- type: projection zoom with freeform mirrors
- elements: 8
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Projector lens for a screen at a steep angle. A zoom lens of 8 elements is followed by two plane
mirrors that turn to move the picture, by four freeform mirrors that enlarge it and take out the
distortion, and by a plane folding mirror. By Canon Kabushiki Kaisha, from the patent "Projection
optical system and a projection type image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 5.1 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.25.
- Fields, object height in mm, as (x, y): (0, 0), (7.112, 0), (0, 5.334), (7.112, 5.334).
- Image plane at the printed distance, the last thickness.

| position | focal length | d4 | d7 | d10 | d12 | d15 |
|---|---|---|---|---|---|---|
| 1 | 53.13 | 2.98 | 1.71 | 2.69 | 26.74 | 23.96 |
| 2 | 63.26 | 12.2 | 1.5 | 5.13 | 14.24 | 25 |
| 3 | 79.28 | 24.27 | 2 | 8.87 | 1.86 | 21.07 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28 | 1.51633 / 64.14 | color splitting prism |
| 2 | sphere | infinity | 5 | air |  |
| 3 | sphere | -91.51972 | 6.28 | 1.743997 / 44.79 | element 1 |
| 4 | sphere | -29.37358 | d4 | air |  |
| 5 | sphere | -22.50123 | 9.33 | 1.743997 / 44.79 | element 2 |
| 6 | sphere | -18.72277 | 3 | 1.51633 / 64.14 | cemented, element 3 |
| 7 | sphere | -26.04898 | d7 | air |  |
| 8 | sphere | -23.27059 | 9.09 | 1.698947 / 30.13 | element 4 |
| 9 | sphere | 99.02868 | 14.75 | 1.48749 / 70.24 | cemented, element 5 |
| 10 | sphere | -40.65154 | d10 | air |  |
| 11 | even asphere | 71.45785 | 15.41 | 1.583126 / 59.37 | element 6, asphere |
| 12 | even asphere | -65.95635 | d12 | air | asphere |
| 13 | sphere | 91.71364 | 4.39 | 1.761821 / 26.52 | element 7 |
| 14 | sphere | 124.73891 | 3 | 1.517417 / 52.43 | cemented, element 8 |
| 15 | sphere | 41.31146 | d15 | air |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | -35.3553391 | mirror | turning mirror 1, plane |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | -68.6735039 | mirror | turning mirror 2, plane |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | -73.38281 | mirror | freeform mirror 1 |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | 76.2487478 | mirror | freeform mirror 2 |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | -102.442086 | mirror | freeform mirror 3 |
| 26 | coordinate break |  | 0 |  |  |
| 27 | XY polynomial | infinity | 114.6458686 | mirror | freeform mirror 4 |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | -1317.3436686 | mirror | folding mirror, plane |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.37975 | -1.28354E-06 | -1.8389E-10 | 7.2425E-13 | -3.33502E-16 |
| 12 | -0.747343 | -3.24151E-07 | 4.11351E-11 | 4.23451E-13 | -1.90584E-16 |

| term | surface 21 | surface 23 | surface 25 | surface 27 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^0 y^2 | 4.797E-04 | 0.0015548 | 0.0014917 | 0.0028524 |
| x^0 y^3 | -7.2871E-06 | -5.5871E-06 | -5.2922E-06 | 3.4105E-06 |
| x^0 y^4 | 1.0135E-07 | 3.4389E-08 | 3.0874E-07 | 2.5662E-08 |
| x^0 y^5 | -5.4117E-10 | 2.4114E-10 | 6.2194E-09 | 2.0393E-11 |
| x^0 y^6 | -6.6674E-12 | -6.4438E-12 | -2.5752E-10 | -3.0248E-12 |
| x^2 y^0 | 1.2077E-04 | 0.0014553 | 0.0032484 | 0.0029404 |
| x^2 y^1 | -7.3455E-06 | -8.5818E-06 | -1.0648E-05 | 1.7886E-06 |
| x^2 y^2 | 1.1421E-07 | 2.4418E-08 | -2.1189E-07 | 3.7738E-08 |
| x^2 y^3 | -2.4699E-09 | -1.3847E-10 | 4.1558E-09 | 1.8465E-10 |
| x^2 y^4 | 3.0202E-11 | 3.3396E-12 | 1.0885E-11 | 3.5424E-13 |
| x^4 y^0 | 9.2209E-09 | 1.033E-08 | 1.1785E-07 | 2.1234E-08 |
| x^4 y^1 | -1.0265E-09 | -3.5171E-10 | 1.3541E-10 | 1.0256E-10 |
| x^4 y^2 | 5.9438E-12 | -4.32E-12 | -1.3788E-10 | 9.9476E-13 |
| x^6 y^0 | 7.0955E-12 | -6.5298E-13 | -1.7447E-10 | 1.1258E-13 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 16 | 0 | 0 | 0 | -45 | 0 | decenter first |
| 18 | 35.355339 | 0 | 142.85092 | 38.55719 | -64.721701 | decenter first |
| 20 | 36.790693 | 0 | -180 | -2.1352508 | -90 | decenter first |
| 22 | 0 | 42.906701 | -0.6590821 | 0 | 0 | decenter first |
| 24 | 0 | 45.767384 | 1.0230594 | 0 | 0 | decenter first |
| 26 | 0 | 64.005052 | 14.816044 | 0 | 0 | decenter first |
| 28 | 0 | 35.446711 | 10.819088 | -45.000453 | 89.936244 | decenter first |
| 30 | 992.04558 | -1316.2614 | 135.00047 | 0.0450823 | -90 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| size_x | half width of the picture on the screen | position 1, display point x = 7.112 | 905.017 | mm | 10 | printed | Table 1 in text.md |
| size_y | half height of the picture on the screen | position 1, display point y = 5.334 | 687.286 | mm | 4 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table starts at the color splitting prism and does not give the distance of the display from
  it. With 5.1 mm (calculated) the zoom lens keeps its image at the same place at all three
  positions, and the picture on the screen is sharp.
- Misprint corrected: space 11 is 15.41. The table prints 15.31, but the places of surfaces 11 and
  12 are 82.83 and 98.24. Space 12 is 26.74 at the wide end in table 4; table 2 has 26.84.
- The patent gives the place of each surface in X, Y and Z and the angle between the light and each
  mirror. The mirrors stand so that the middle ray meets their printed places in turn. The patent
  does not say to which side the local axes of the freeform mirrors point. All 256 choices were
  tried with real rays: the one used here is the sharpest (1.2 mm at the wide end, the next 2.0 mm)
  and gives a rectangle without distortion.
- The half picture is by calculation 912 by 687 mm at the wide end and 610 by 455 mm at the tele
  end. Table 1 prints 905 by 687 and 600 by 454.
- The focal length in the table of the positions is that of the zoom lens alone (surfaces 1 to 15).
  The text prints 53.13 and 79.28 mm for the ends; the calculated ones are 53.2 and 79.8, because
  the spaces are printed with two decimals.
- The picture is moved by turning mirror 1 about Y by up to 0.968 degrees (wide end) or 1.935
  degrees (tele end), and mirror 2 by up to 1.465 degrees at the tele end.
- A coordinate break first moves the axes, then turns them about x, y and z. The numbers are
  calculated from the places and angles of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
