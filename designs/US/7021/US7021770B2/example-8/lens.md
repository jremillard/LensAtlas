# US7021770B2, example 8: four free-form mirrors for a projection television

- lens: US7021770B2/example-8
- source: US7021770B2
- example: Example 8, in text.md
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
middle of the screen at 38.07 degrees.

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
- Stop: surface 5.
- Numerical aperture at the object 0.1613.
- Fields, object height in mm as (x, y): (0, 0), (0, 3.736), (0, -3.736), (6.641, 0), (6.641,
  3.736), (6.641, -3.736).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 33.2053347 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | 106377.218 | -180.8540409 | mirror | surface M1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | 267.91 | 257.922029 | mirror | stop, surface M2 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 570.148 | -241.14282 | mirror | surface M3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | -993.286 | 279.4745147 | mirror | surface M4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -337.3900186 | mirror | flat folding mirror, surface M5 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 300 | mirror | flat folding mirror, surface M6 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | -94390 | -0.4304 | -310.9 | 26.45 |
| x^0 y^1 | 0.1684 | 0.04674 | 0.07535 | -1.238 |
| x^2 y^0 | -0.002258 | -1.645000E-04 | 5.066000E-04 | -0.001032 |
| x^0 y^2 | -0.002369 | -1.742000E-04 | 0.001925 | 0.001167 |
| x^2 y^1 | -9.083000E-06 | 6.569000E-08 | -1.293000E-05 | 1.086000E-05 |
| x^0 y^3 | 1.096000E-05 | 1.008000E-06 | -6.269000E-06 | 6.456000E-06 |
| x^4 y^0 | 8.012000E-09 | 7.508000E-10 | 2.246000E-07 | 1.133000E-09 |
| x^2 y^2 | -4.285000E-08 | -2.565000E-10 | 4.088000E-07 | -1.795000E-07 |
| x^0 y^4 | 2.231000E-08 | -2.336000E-09 | 5.380000E-08 | -4.084000E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.9866803 | -13.82 | 0 | 0 | decenter first |
| 4 | 0 | -18.6236542 | 1.706 | 0 | 0 | decenter first |
| 6 | 0 | -8.9906728 | -1.984 | 0 | 0 | decenter first |
| 8 | 0 | -325.7832276 | 44.422 | 0 | 0 | decenter first |
| 10 | 0 | 185.2881146 | -63.858 | 0 | 0 | decenter first |
| 12 | 0 | -167.3959463 | 8.596 | 0 | 0 | decenter first |
| 14 | 0 | -1.802 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| a | angle of incidence on the screen | middle of the picture | 38.07 | deg | 0.1 | printed | table 77 |
| d | way of the light from the fourth mirror to the screen | middle of the picture | 1000 | mm | 2 | printed | table 77 |
| hx | image height in x | object height x = 6.6415 mm | 553.0 | mm | 19.4 | printed | table, size of the screen |
| hy | half image height in y | from object height y = -3.736 mm to 3.736 mm | 311.0 | mm | 10.9 | printed | table, size of the screen |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The angle of the light on the screen and the length of its way from the last curved mirror are
  printed in table 77. Both follow, which shows that the table was read rightly.
- The picture comes out up to 3 % larger than the printed screen. The patent says that the picture
  is to be fitted to the screen by zooming within a few percent.
- The table has no row for the stop, unlike the other examples. The stop is taken at the second
  mirror: with the main rays through its middle the picture is sharp in all corners and the angle
  on the screen is the printed one. With the stop at the first mirror, or with light at right
  angles to the panel, the picture is blurred by 10 to 20 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
