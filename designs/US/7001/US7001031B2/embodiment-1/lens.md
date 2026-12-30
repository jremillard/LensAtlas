# Projector with six curved mirrors, 100 times, F/2

- lens: US7001031B2/embodiment-1
- source: US7001031B2
- example: Numerical embodiment 1, table 1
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
- Numerical aperture at the object 0.25.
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
| x^2 y^0 | -0.0015986 | 6.905300E-04 | -0.003933 | -7.098700E-04 | -0.011437 | -0.001102 |
| x^0 y^2 | -0.0026299 | 2.572200E-04 | -0.0028892 | -0.0046682 | -0.0028705 | 0.0031127 |
| x^2 y^1 | -1.068400E-05 | -1.296100E-05 | -4.861400E-06 | 1.037200E-04 | 5.488100E-05 | -1.485100E-05 |
| x^0 y^3 | -2.163200E-07 | -1.265500E-05 | -1.279600E-05 | -2.203700E-06 | -4.524900E-07 | -2.395100E-05 |
| x^4 y^0 | -1.120100E-07 | -1.006800E-07 | -3.490900E-08 | -4.099000E-08 | -9.516500E-07 | -9.938600E-08 |
| x^2 y^2 | -1.478200E-07 | -1.454300E-07 | 4.398100E-08 | -4.496500E-07 | -6.987900E-07 | -3.397400E-07 |
| x^0 y^4 | -1.205300E-07 | -1.683500E-07 | 8.158800E-08 | 4.587400E-07 | -2.484800E-08 | 3.150000E-07 |
| x^4 y^1 | -1.060600E-09 | -1.717200E-09 | -1.045900E-09 | -1.147200E-08 | 1.283600E-08 | 9.252500E-10 |
| x^2 y^3 | -6.391400E-11 | -2.128900E-09 | -3.362900E-09 | -3.481600E-08 | 4.502100E-09 | 5.014700E-09 |
| x^0 y^5 | -1.490200E-09 | -1.376000E-09 | -1.262200E-09 | -4.709600E-09 | -8.632400E-10 | -3.117400E-09 |
| x^6 y^0 | -2.019200E-11 | -4.620600E-12 | -5.894500E-13 | -1.376900E-10 | 2.205300E-11 | 2.636200E-11 |
| x^4 y^2 | -2.516800E-11 | -3.233500E-11 | 9.922500E-12 | 4.393400E-10 | -2.398300E-10 | 4.098300E-11 |
| x^2 y^4 | 2.099800E-11 | -2.816400E-11 | 1.918900E-11 | 1.810400E-10 | -7.342500E-11 | -7.545100E-11 |
| x^0 y^6 | -1.361200E-11 | -2.051400E-11 | 8.585900E-13 | -8.873600E-11 | 1.232300E-11 | 1.503100E-11 |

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
  within 1.1 to 1.6 mm (rms diameter) at the full aperture. The magnification is 97.6 across and
  98.0 along y.
- Numerical embodiment 2 is not here: with the printed 2360 mm to the screen its picture is only
  64 times larger and not sharp. Both come right at about 3600 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
