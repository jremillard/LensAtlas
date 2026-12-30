# US6991338B2, embodiment 3: lens group and free-form mirrors for a slanted screen

- lens: US6991338B2/embodiment-3
- source: US6991338B2
- example: Embodiment 3, in text.md
- type: projection
- elements: 10
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A lens group of round lenses and four free-form mirrors throw the picture of a small panel (17.4
mm x 9.8 mm) onto a 60 inch screen that is turned by 42.53 degrees to the light. The panel and its
cover glass are turned by 10 degrees to the lens group.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and an angle in the plane of the drawing. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes the coefficient of x^m y^n as Cmn; the surfaces have no
  base curve (radius infinity).
- Index numbers are at the d line. The patent prints the Abbe number of these materials as 0, so
  it is not known; 0 is written here.

## System

- Object at a distance of 0.475 from surface 1.
- Stop: surface 5, diameter 18.
- Aperture: 18 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.9), (0, -4.9), (8.7, 0), (8.7, 4.9), (8.7,
  -4.9).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 31, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3 | 1.48927 / 0 | surface C1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | 49.71 | air | surface C2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 1.2280835 | air | stop, surface Stop in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | 150.362 | 4.0016963 | 1.48915 / 0 | surface S1 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -50.012 | 3.005328 | air | surface S2 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | -92.245 | 1.9892636 | 1.83932 / 0 | surface S3 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | 68.215 | 5.0061761 | 1.51976 / 0 | surface S4 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -54.407 | 6.2852365 | air | surface S5 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | 126.653 | 2.0008481 | 1.83932 / 0 | surface S6 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | 84.514 | 8.0016561 | 1.48915 / 0 | surface S7 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | -98.442 | 134.990656 | air | surface S8 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | XY polynomial | infinity | -106.9942989 | mirror | surface R1 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | XY polynomial | infinity | 139.386919 | mirror | surface R2 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | XY polynomial | infinity | -122.9756334 | mirror | surface R3 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | XY polynomial | infinity | 898.8444235 | mirror | surface R4 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 23 | surface 25 | surface 27 | surface 29 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -4.376760E-04 | 6.475350E-04 | 0.00125 | 0.00423513 |
| x^0 y^2 | -0.0010421 | -8.614200E-04 | 1.000000E-05 | 0.00256563 |
| x^2 y^1 | 3.078180E-06 | 9.262200E-06 | 1.295220E-05 | -1.840620E-05 |
| x^0 y^3 | 1.353350E-08 | 5.489770E-06 | 6.621160E-06 | -9.576300E-06 |
| x^4 y^0 | 2.660100E-08 | -1.131110E-08 | -1.200270E-07 | 1.052670E-09 |
| x^2 y^2 | 7.308540E-08 | 4.122780E-08 | 8.087540E-08 | 1.206950E-07 |
| x^0 y^4 | 4.324010E-08 | 9.107100E-08 | 1.662260E-07 | 6.437820E-08 |
| x^4 y^1 | 4.034720E-10 | 8.702390E-10 | 3.322650E-09 | 1.574930E-10 |
| x^2 y^3 | -2.378100E-11 | 1.601650E-10 | 4.221560E-09 | -2.503600E-10 |
| x^0 y^5 | 4.407060E-11 | 1.778150E-10 | 2.199800E-09 | -2.021400E-11 |
| x^6 y^0 | 1.917660E-12 | -3.590110E-13 | 5.606460E-12 | 3.369770E-13 |
| x^4 y^2 | -5.083500E-12 | -1.939100E-11 | 2.274630E-11 | -1.889870E-13 |
| x^2 y^4 | -1.359200E-11 | -4.318000E-11 | 3.601270E-11 | 6.761970E-13 |
| x^0 y^6 | -4.736300E-12 | -2.982800E-11 | -3.074100E-19 | -1.773000E-12 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0.53 | 0 | 0 | 0 | decenter first |
| 4 | 0 | 8.59 | -10 | 0 | 0 | decenter first |
| 6 | 0 | -0.0033047 | 0 | 0 | 0 | decenter first |
| 8 | 0 | 0.0051916 | 0 | 0 | 0 | decenter first |
| 10 | 0 | -0.0018986 | 0 | 0 | 0 | decenter first |
| 12 | 0 | -0.0055158 | 0 | 0 | 0 | decenter first |
| 14 | 0 | 0.0006972 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -0.0014418 | 0 | 0 | 0 | decenter first |
| 18 | 0 | 0.0025958 | 0 | 0 | 0 | decenter first |
| 20 | 0 | 0.0005351 | 0 | 0 | 0 | decenter first |
| 22 | 0 | -0.000895 | 13.42 | 0 | 0 | decenter first |
| 24 | 0 | 25.5427642 | 29.42 | 0 | 0 | decenter first |
| 26 | 0 | -39.9805466 | -16 | 0 | 0 | decenter first |
| 28 | 0 | -76.8307444 | -10.65 | 0 | 0 | decenter first |
| 30 | 0 | -351.1586691 | -21.19 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| hx | image height in x | object height x = 8.7 mm | 664.1 | mm | 12 | printed | text, size of the screen |
| hy | full image height in y | from object height y = -4.9 mm to 4.9 mm | 747.2 | mm | 12 | printed | text, size of the screen |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent does not print the distance of the panel from its cover glass. 0.475 mm gives the
  sharpest picture; there the blur is 0.2 to 0.6 mm on the screen.
- The middle of the picture lies 6 mm above the middle of the screen.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
