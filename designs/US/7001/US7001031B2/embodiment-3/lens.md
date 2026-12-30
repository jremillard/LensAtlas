# Projector with six curved mirrors, 100 times, F/2.5

- lens: US7001031B2/embodiment-3
- source: US7001031B2
- example: Numerical embodiment 3, table 3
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
- Numerical aperture at the object 0.2.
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
| x^2 y^0 | -0.0029254 | -0.0027656 | -0.0052623 | -0.0014466 | -0.010676 | -0.0027128 |
| x^0 y^2 | -0.0028229 | 6.159300E-05 | -0.0024773 | -0.0020388 | -0.0016892 | 0.0036533 |
| x^2 y^1 | -2.562900E-05 | -1.078100E-05 | 7.370200E-06 | 1.875200E-04 | 2.384500E-05 | -3.024600E-06 |
| x^0 y^3 | -8.390200E-06 | -2.047900E-05 | -1.692300E-05 | -2.719500E-08 | 2.015100E-06 | -2.175600E-05 |
| x^4 y^0 | 5.959400E-08 | 5.815100E-08 | -1.427100E-07 | -2.206200E-06 | -7.147700E-07 | 6.475700E-07 |
| x^2 y^2 | 1.773000E-08 | 4.563600E-07 | 1.078500E-07 | -8.918400E-07 | -8.612200E-08 | -4.831800E-07 |
| x^0 y^4 | -2.159200E-07 | -2.613000E-07 | 1.074400E-07 | 1.189100E-07 | -1.621600E-07 | 2.662000E-07 |
| x^4 y^1 | -2.555100E-09 | 7.636000E-10 | 4.949000E-10 | -4.668700E-08 | 3.195100E-09 | 4.938800E-09 |
| x^2 y^3 | 2.675900E-09 | 7.400500E-09 | -2.483800E-09 | -3.743000E-09 | -4.137000E-09 | 5.472700E-09 |
| x^0 y^5 | -1.738200E-09 | -3.055700E-09 | -1.480600E-09 | -1.995500E-09 | -1.105800E-09 | -2.744900E-09 |
| x^6 y^0 | 1.720900E-11 | 2.627100E-11 | -7.303700E-12 | 1.762100E-09 | -8.160200E-11 | -1.769600E-10 |
| x^4 y^2 | -4.387200E-11 | 2.348400E-11 | 4.146000E-11 | 9.735200E-10 | -8.222700E-11 | 2.536700E-10 |
| x^2 y^4 | 1.170100E-11 | 9.866100E-11 | 4.520800E-11 | 9.177900E-11 | -5.560800E-11 | -7.464900E-11 |
| x^0 y^6 | -1.180400E-11 | -4.745000E-11 | -3.794400E-12 | -3.810300E-11 | 1.883000E-11 | 1.443500E-11 |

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
  within 1.0 to 1.3 mm (rms diameter) at the full aperture. The magnification is 98.8 across and
  98.3 along y.
- Numerical embodiment 2 is not here: with the printed 2360 mm to the screen its picture is only
  64 times larger and not sharp. Both come right at about 3600 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
