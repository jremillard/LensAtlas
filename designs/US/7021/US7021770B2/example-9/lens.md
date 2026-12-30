# US7021770B2, example 9: four free-form mirrors for a projection television

- lens: US7021770B2/example-9
- source: US7021770B2
- example: Example 9, in text.md
- type: projection
- elements: 6
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

Four free-form mirrors and two flat folding mirrors throw the picture of a small panel (26.624 mm
x 19.968 mm) onto the screen of a projection television (1024 mm x 768 mm). The light meets the
middle of the screen at 50.85 degrees.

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
- Numerical aperture at the object 0.1667.
- Fields, object height in mm as (x, y): (0, 0), (0, 9.984), (0, -9.984), (13.312, 0), (13.312,
  9.984), (13.312, -9.984).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35.3090392 | air | plane parallel to the panel, not in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | 47670.865 | -186.1811419 | mirror | surface M1 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | -4.5189459 | air | stop, stop plane in air, surface APR in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | 266.862 | 250.1578399 | mirror | surface M2 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | 511.833 | -184.6733458 | mirror | surface M3 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | 0.001 | 607.4338779 | mirror | surface M4 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | -243.7242588 | mirror | flat folding mirror, surface M5 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity | 300 | mirror | flat folding mirror, surface M6 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | -64340 | -0.9462 | -118.6 | -187.9 |
| x^0 y^1 | 0.2113 | -0.01537 | 0.1197 | -2.058 |
| x^2 y^0 | -9.706000E-04 | -1.508000E-04 | 6.380000E-04 | -8.631000E-04 |
| x^0 y^2 | -0.001863 | -1.841000E-04 | 0.001251 | 0.001908 |
| x^2 y^1 | 7.277000E-06 | 7.947000E-08 | -4.052000E-06 | 5.097000E-06 |
| x^0 y^3 | 5.779000E-06 | 2.548000E-07 | -3.980000E-06 | 6.368000E-06 |
| x^4 y^0 | 1.856000E-08 | 5.091000E-09 | 1.494000E-07 | 2.201000E-09 |
| x^2 y^2 | 1.133000E-07 | 9.101000E-09 | 2.385000E-07 | -5.440000E-08 |
| x^0 y^4 | 9.931000E-08 | 3.779000E-09 | 6.638000E-08 | -2.417000E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -37.079892 | -10.11 | 0 | 0 | decenter first |
| 4 | 0 | -11.8322922 | 0.649 | 0 | 0 | decenter first |
| 6 | 0 | 5.539017 | 0.682 | 0 | 0 | decenter first |
| 8 | 0 | 4.1084771 | -1.663 | 0 | 0 | decenter first |
| 10 | 0 | -434.3523416 | 57.378 | 0 | 0 | decenter first |
| 12 | 0 | 281.6237368 | -78.829 | 0 | 0 | decenter first |
| 14 | 0 | -274.7748359 | -2.937 | 0 | 0 | decenter first |
| 16 | 0 | 5.416 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| a | angle of incidence on the screen | middle of the picture | 50.85 | deg | 0.1 | printed | table 77 |
| d | way of the light from the fourth mirror to the screen | middle of the picture | 1394 | mm | 2 | printed | table 77 |
| hx | image height in x | object height x = 13.312 mm | 512.0 | mm | 17.9 | printed | table, size of the screen |
| hy | half image height in y | from object height y = -9.984 mm to 9.984 mm | 384.0 | mm | 13.4 | printed | table, size of the screen |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The angle of the light on the screen and the length of its way from the last curved mirror are
  printed in table 77. Both follow, which shows that the table was read rightly.
- The picture comes out up to 3 % larger than the printed screen. The patent says that the picture
  is to be fitted to the screen by zooming within a few percent.
- The radius of the fourth mirror is printed as 0.000 and its conic constant as -187.9. With a
  radius of practically zero (0.001 mm is written here) the mirror is a cone with free-form terms.
  This gives a sharp picture that is centered on the screen within 0.2 mm; with a flat base curve
  the picture would be 128 mm off.
- The stop is an ellipse: the printed F-number is 3.0 in x and 4.5 in y. The aperture here is that
  of the x direction.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
