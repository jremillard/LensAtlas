# Projector with six curved mirrors, 100 times, F/2.8

- lens: US7001031B2/embodiment-4
- source: US7001031B2
- example: Numerical embodiment 4, table 4
- type: projection
- elements: 7
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A projector without lenses, by Canon. Six mirrors with free shapes throw the picture of a tiny
liquid crystal chip steeply upwards onto a 70 inch screen 2.4 m away. The light comes to the
screen under 40 degrees, and still the picture is a sharp rectangle. Between the fifth and the
last mirror there is a first small picture in the air. Mirrors have no color error. The block of
glass at the start joins the three colors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the length of the path between the mirrors and the angle of each mirror against
  the axis of the chip. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C(mn), with m for x and n for y.
- Field (x, y): a point of the chip, in mm. The middle ray of each beam starts parallel to the z axis.
- Index and Abbe number of the prism are at the d line (587.56 nm).

## System

- Object at a distance of 11 from surface 1.
- Stop: 100000 in front of surface 1. The text calls the side of the chip substantially telecentric, so the middle rays start parallel to the axis.
- Numerical aperture at the object 0.1786.
- Fields, object height in mm as (x, y): (0, 0), (0, 5.35), (0, -5.35), (7.1, 0), (7.1, 5.35),
  (7.1, -5.35).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28 | 1.87269 / 32.33 | color prism, front |
| 2 | sphere | infinity | 40 | air | color prism, back |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -53.4603915 | mirror | mirror 1 |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 46.3208596 | mirror | mirror 2 |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -53.9276428 | mirror | mirror 3 |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 46.6287577 | mirror | mirror 4 |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -79.4652834 | mirror | mirror 5 |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 2138.8863774 | mirror | mirror 6 |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0028814 | -0.0028115 | -0.0053683 | -0.0023054 | -0.010472 | -0.0027382 |
| x^0 y^2 | -0.0028898 | 5.024600E-05 | -0.0024331 | -0.0019285 | -0.0015474 | 0.0035875 |
| x^2 y^1 | -2.449000E-05 | -5.928800E-06 | 8.884600E-06 | 2.158900E-04 | 1.973800E-05 | -1.920200E-06 |
| x^0 y^3 | -7.877300E-06 | -1.994300E-05 | -1.738400E-05 | -9.320600E-07 | 2.546800E-06 | -2.041400E-05 |
| x^4 y^0 | 9.183400E-08 | 7.437300E-08 | -1.531700E-07 | -2.505000E-06 | -7.107700E-07 | 6.866900E-07 |
| x^2 y^2 | 5.843300E-08 | 5.709700E-07 | 1.301200E-07 | -1.070300E-06 | 1.680600E-08 | -4.990200E-07 |
| x^0 y^4 | -2.096700E-07 | -2.593900E-07 | 1.119500E-07 | 1.342300E-07 | -1.876800E-07 | 2.450000E-07 |
| x^4 y^1 | -2.696700E-09 | 1.116200E-09 | 7.204100E-10 | -5.664100E-08 | 2.425600E-09 | 4.821200E-09 |
| x^2 y^3 | 3.457700E-09 | 8.849500E-09 | -2.231900E-09 | -2.885600E-09 | -4.678900E-09 | 5.318200E-09 |
| x^0 y^5 | -1.702600E-09 | -2.861800E-09 | -1.472700E-09 | -2.095100E-09 | -1.528900E-09 | -2.425100E-09 |
| x^6 y^0 | 3.296100E-11 | 3.181900E-11 | -8.389000E-12 | 2.263800E-09 | -1.121200E-10 | -2.013700E-10 |
| x^4 y^2 | -3.494300E-11 | 2.644100E-11 | 4.635900E-11 | 1.238300E-09 | -4.946900E-11 | 2.805800E-10 |
| x^2 y^4 | 1.637600E-11 | 1.105500E-10 | 4.896400E-11 | 8.334000E-11 | -6.402700E-11 | -7.045900E-11 |
| x^0 y^6 | -1.305800E-11 | -4.807500E-11 | -5.481800E-12 | -4.443500E-11 | 2.336200E-11 | 1.142900E-11 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -27 | 0 | 0 | decenter first |
| 5 | 0 | -27.23943 | 10 | 0 | 0 | decenter first |
| 7 | 0 | -34.9052713 | 11 | 0 | 0 | decenter first |
| 9 | 0 | -26.3022688 | 13 | 0 | 0 | decenter first |
| 11 | 0 | -37.7592235 | 11 | 0 | 0 | decenter first |
| 13 | 0 | -42.2524407 | -3 | 0 | 0 | decenter first |
| 15 | 0 | -997.3790977 | -15 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_x | width of the picture divided by the width of the chip | object points (0, 0) and (7.1, 0) | 100.1 |  | 2.5 | printed | text: 14.2 mm wide chip, 1422 mm wide screen |
| magnification_y | height of the picture divided by the height of the chip | object points (0, 5.35) and (0, -5.35) | 99.7 |  | 2.5 | printed | text: 10.7 mm high chip, 1067 mm high screen |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent gives the angles of the mirrors, counted counterclockwise, and does not say on which
  side y grows. With y growing to the other side the picture is blurred by hundreds of mm, with
  the side taken here it is sharp to 2 mm. So the angles have the other sign here.
- The text says that the stop lies between the second and the third mirror and gives no place.
- Traced with light parallel to the axis in the middle of each beam: the points meet on the screen
  within 0.9 to 1.1 mm (rms diameter) at the full aperture. The magnification is 99.0 across and
  98.5 along y.
- Numerical embodiment 2 is not here: with the printed 2360 mm to the screen its picture is only
  64 times larger and not sharp. Both come right at about 3600 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
