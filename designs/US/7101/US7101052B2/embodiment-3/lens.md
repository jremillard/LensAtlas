# US7101052B2, embodiment 3: scanning projector with free-form mirrors

- lens: US7101052B2/embodiment-3
- source: US7101052B2
- example: Embodiment 3, in text.md
- type: projection
- elements: 8
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A single point of light is thrown onto a slanted screen (50 mm diagonal, turned by 60 degrees) by
three small lenses, a mirror that tilts in two directions, three free-form mirrors and a plane
mirror. The tilting mirror draws the picture point by point.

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

- Object at a distance of 7 from surface 1.
- Stop: surface 8, the scanning mirror.
- Numerical aperture at the object 0.0625.
- Fields, object height in mm as (x, y): (0, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 7.431 | 1.02 | 1.60524 / 60.64 | surface 1 in the patent |
| 2 | sphere | -5.135 | 1.88 | air | surface 2 in the patent |
| 3 | sphere | -5 | 0.5 | 1.85415 / 23.78 | surface 3 in the patent |
| 4 | sphere | -32.274 | 0.5 | air | surface 4 in the patent |
| 5 | sphere | 8.037 | 3 | 1.49353 / 57.4 | surface 5 in the patent |
| 6 | sphere | -7.745 | 4.12 | air | surface 6 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | -7.249072 | mirror | stop, scanning mirror, shown in its middle position, surface 7 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 9.2071451 | mirror | surface 8 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -8.1705297 | mirror | surface 9 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 9.207583 | mirror | surface 10 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | -30.6946858 | mirror | plane mirror, surface 11 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 10 | surface 12 | surface 14 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 0.00904333 | -0.0394843 | 0.0187452 |
| x^0 y^2 | 0.0222801 | -0.0279179 | 0.0129299 |
| x^2 y^1 | 0.00556881 | 0.00381707 | -0.00106388 |
| x^0 y^3 | 0.00356556 | 0.00217674 | 0.00113796 |
| x^4 y^0 | 1.718220E-04 | 1.510110E-05 | 2.215690E-06 |
| x^2 y^2 | 3.216170E-04 | 2.030300E-05 | 3.864400E-04 |
| x^0 y^4 | -1.005690E-04 | -9.793160E-06 | -2.681640E-04 |
| x^4 y^1 | 5.405200E-05 | -1.701630E-17 | -2.727860E-17 |
| x^2 y^3 | -1.915340E-04 | -2.682620E-19 | -5.403920E-17 |
| x^0 y^5 | -7.153060E-05 | -5.364290E-20 | -3.316580E-18 |
| x^6 y^0 | 8.460890E-06 | -3.774540E-33 | -3.990410E-30 |
| x^4 y^2 | -2.730920E-05 | -3.954430E-32 | -3.990410E-29 |
| x^2 y^4 | 1.634980E-05 | -3.954430E-32 | -3.990410E-29 |
| x^0 y^6 | -8.432480E-06 | -3.990410E-33 | -3.976920E-30 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 7 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 9 | 0 | -3.3834089 | -5 | 0 | 0 | decenter first |
| 11 | 0 | -3.3527568 | -5.18 | 0 | 0 | decenter first |
| 13 | 0 | -3.8326158 | -2.17 | 0 | 0 | decenter first |
| 15 | 0 | -3.90729 | -16.89 | 0 | 0 | decenter first |
| 17 | 0 | -25.6542524 | 20.11 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length | x direction | -3.54649 | mm | 0.014 | printed | text, f3(90) and f3(0) |
| fy | focal length | y direction | -5.25468 | mm | 0.021 | printed | text, f3(90) and f3(0) |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The mirror that draws the picture stands in its middle position here. The patent prints its
  angles for the image heights 100, 50, 0, -50 and -100 % in y: 5.33, 2.66, 0, -2.63 and -5.08
  degrees. Turned by these angles in the trace, the light lands at 20, 10, 0, -10 and -20 mm
  within 0.2 mm, as it should.
- The focal lengths are those of a thin bundle around the middle ray, in the two directions. The
  minus sign is the patent's: there is one intermediate image.
- The patent prints only "Fno 8". It is taken on the side of the light source, so the numerical
  aperture there is 1 / 16.
- The table prints 7.00 mm from the light source to the first lens, the text uses 6.996 mm. 7.00
  is used here.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
