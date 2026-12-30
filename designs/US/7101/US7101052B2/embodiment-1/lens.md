# US7101052B2, embodiment 1: scanning projector with free-form mirrors

- lens: US7101052B2/embodiment-1
- source: US7101052B2
- example: Embodiment 1, in text.md
- type: projection
- elements: 5
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A row of light points 8 mm long is thrown onto a slanted screen (300 mm diagonal, turned by 45
degrees) by a tilting plane mirror and four free-form mirrors. The tilting mirror draws the
picture line by line.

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
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 24 from surface 1.
- Stop: surface 1, diameter 3.
- Aperture: 3 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (2, 0), (4, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 7 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | infinity | -29.9065778 | mirror | scanning mirror, shown in its middle position, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 29.037411 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -28.6859947 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 33.2172091 | mirror | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -361.8002222 | mirror | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.00701247 | -0.00218197 | -0.014152 | -0.0131404 |
| x^0 y^2 | 0.00689532 | -0.00197978 | -0.0273356 | -0.00886201 |
| x^2 y^1 | -5.555000E-05 | -2.167800E-04 | -5.750230E-04 | 7.705680E-05 |
| x^0 y^3 | -5.624800E-05 | -2.381210E-04 | -0.00182568 | 2.118810E-05 |
| x^4 y^0 | 5.438750E-07 | 2.819180E-06 | 1.829350E-05 | -1.701950E-06 |
| x^2 y^2 | -1.252380E-07 | 7.940600E-06 | -5.046560E-06 | -3.532940E-06 |
| x^0 y^4 | -7.697110E-07 | 5.161270E-06 | -2.534420E-04 | -1.439520E-06 |
| x^4 y^1 | -3.757810E-09 | -2.948330E-08 | 3.804180E-06 | 3.419510E-09 |
| x^2 y^3 | -4.476310E-08 | -1.509610E-07 | 1.507460E-06 | 4.726280E-08 |
| x^0 y^5 | -5.811330E-08 | -1.871690E-07 | -5.463790E-05 | 3.503860E-08 |
| x^6 y^0 | 1.614120E-10 | 6.404560E-10 | 4.135810E-08 | -1.781680E-10 |
| x^4 y^2 | -8.490580E-10 | -7.268210E-09 | 3.804810E-07 | -2.105400E-10 |
| x^2 y^4 | 2.472270E-10 | 4.971200E-09 | 2.539560E-08 | -1.913910E-09 |
| x^0 y^6 | -9.186930E-10 | 6.482440E-09 | -5.902610E-06 | -8.757910E-10 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 4 | 0 | -13.9477275 | -10 | 0 | 0 | decenter first |
| 6 | 0 | -7.7826513 | -2 | 0 | 0 | decenter first |
| 8 | 0 | -8.772885 | 8 | 0 | 0 | decenter first |
| 10 | 0 | -15.4856133 | 7.19 | 0 | 0 | decenter first |
| 12 | 0 | -116.1761817 | 27.2 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length | x direction | -11.5646 | mm | 0.046 | printed | text, f1(90) and f1(0) |
| fy | focal length | y direction | -13.9276 | mm | 0.056 | printed | text, f1(90) and f1(0) |
| hx | image height in x | object height x = 4 mm | 120 | mm | 0.6 | printed | text, size of the screen |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The mirror that draws the picture stands in its middle position here. The patent prints its
  angles for the image heights 100, 50, 0, -50 and -100 % in y: 2.437, 1.286, 0, -1.35 and -2.753
  degrees. Turned by these angles in the trace, the light lands at 90, 45, 0, -45 and -90 mm
  within 0.2 mm, as it should.
- The focal lengths are those of a thin bundle around the middle ray, in the two directions. The
  minus sign is the patent's: there is one intermediate image.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
