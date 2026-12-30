# US7021770B2, example 10: four free-form mirrors for a projection television

- lens: US7021770B2/example-10
- source: US7021770B2
- example: Example 10, in text.md
- type: projection
- elements: 6
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

Four free-form mirrors and two flat folding mirrors throw the picture of a small panel (13.283 mm
x 7.472 mm) onto the screen of a projection television (1106 mm x 622 mm). The light meets the
middle of the screen at 55.68 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z from the middle of the screen and a
  rotation about x, whose positive direction is opposite to the one here. The shifts, tilts and
  distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes the free-form terms by the two directions of the surface,
  as here.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 7.
- Numerical aperture at the object 0.1613.
- Fields, object height in mm as (x, y): (0, 0), (0, 3.736), (0, -3.736), (6.641, 0), (6.641,
  3.736), (6.641, -3.736).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 33.1952102 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | 55105.558 | -181.8236655 | mirror | surface M1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 266.893 | 4.584332 | mirror | surface M2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | 260.29408 | air | stop, stop plane in air, surface APR in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 669.724 | -158.5735892 | mirror | surface M3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | -1508.718 | 779.1109186 | mirror | surface M4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 105.101241 | mirror | flat folding mirror, surface M5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | -250 | mirror | flat folding mirror, surface M6 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | -94160 | 0.5482 | -350.7 | 63.32 |
| x^0 y^1 | 0.2665 | 3.794000E-04 | 0.09594 | -1.224 |
| x^2 y^0 | -0.001488 | -1.355000E-04 | 9.897000E-04 | -4.739000E-04 |
| x^0 y^2 | -0.002314 | -1.900000E-04 | 0.001845 | 0.001439 |
| x^2 y^1 | 7.735000E-06 | 3.553000E-07 | -3.058000E-06 | -3.909000E-07 |
| x^0 y^3 | 1.046000E-05 | 6.314000E-07 | -6.449000E-06 | 4.994000E-06 |
| x^4 y^0 | 8.701000E-09 | -5.225000E-09 | 2.237000E-07 | -2.171000E-08 |
| x^2 y^2 | 1.657000E-07 | -1.127000E-08 | 4.923000E-07 | -1.135000E-07 |
| x^0 y^4 | 8.682000E-08 | -6.737000E-09 | 1.248000E-07 | -2.627000E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -29.0974023 | -11.714 | 0 | 0 | decenter first |
| 4 | 0 | -18.2792057 | 0.962 | 0 | 0 | decenter first |
| 6 | 0 | 22.4767191 | 1.264 | 0 | 0 | decenter first |
| 8 | 0 | -29.1231772 | -1.549 | 0 | 0 | decenter first |
| 10 | 0 | -278.9012762 | 43.972 | 0 | 0 | decenter first |
| 12 | 0 | -2.1341837 | -0.587 | 0 | 0 | decenter first |
| 14 | 0 | 621.0209243 | -105.109 | 0 | 0 | decenter first |
| 16 | 0 | 715 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| a | angle of incidence on the screen | middle of the picture | 55.68 | deg | 0.1 | printed | table 77 |
| d | way of the light from the fourth mirror to the screen | middle of the picture | 1650 | mm | 2 | printed | table 77 |
| hx | image height in x | object height x = 6.6415 mm | 553.0 | mm | 19.4 | printed | table, size of the screen |
| hy | half image height in y | from object height y = -3.736 mm to 3.736 mm | 311.0 | mm | 10.9 | printed | table, size of the screen |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The angle of the light on the screen and the length of its way from the last curved mirror are
  printed in table 77. Both follow, which shows that the table was read rightly.
- The picture comes out up to 3 % larger than the printed screen. The patent says that the picture
  is to be fitted to the screen by zooming within a few percent.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
