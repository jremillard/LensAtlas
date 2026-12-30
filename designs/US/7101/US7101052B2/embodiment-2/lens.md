# US7101052B2, embodiment 2: scanning projector with free-form mirrors

- lens: US7101052B2/embodiment-2
- source: US7101052B2
- example: Embodiment 2, in text.md
- type: projection
- elements: 8
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

A row of light points 2.7 mm long is thrown onto a slanted screen (50 mm diagonal, turned by 60
degrees) by three small lenses, a tilting plane mirror and four free-form mirrors. The tilting
mirror draws the picture line by line.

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

- Object at a distance of 5.985 from surface 1.
- Stop: surface 8, the scanning mirror.
- Numerical aperture at the object 0.0625.
- Fields, object height in mm as (x, y): (0, 0), (0.7, 0), (1.35, 0).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 5.034 | 0.5 | 1.60524 / 60.64 | surface 1 in the patent |
| 2 | sphere | -7.162 | 0.5 | air | surface 2 in the patent |
| 3 | sphere | -5 | 0.5 | 1.85415 / 23.78 | surface 3 in the patent |
| 4 | sphere | -22.488 | 0.5 | air | surface 4 in the patent |
| 5 | sphere | 5 | 0.5 | 1.49353 / 57.4 | surface 5 in the patent |
| 6 | sphere | -12.306 | 2 | air | surface 6 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | infinity | -7.1741733 | mirror | stop, scanning mirror, shown in its middle position, surface 7 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 9.6616606 | mirror | surface 8 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -5.7915434 | mirror | surface 9 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 8.1940917 | mirror | surface 10 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -27.5850633 | mirror | surface 11 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 10 | surface 12 | surface 14 | surface 16 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.00475069 | -0.0376538 | 0.0242964 | -0.0127578 |
| x^0 y^2 | 0.0280457 | -0.0299863 | 0.00613921 | -0.00565076 |
| x^2 y^1 | 0.00208057 | 6.482910E-04 | -0.00427999 | 6.912680E-04 |
| x^0 y^3 | 0.00297165 | 0.00214322 | 0.00109084 | -1.482510E-04 |
| x^4 y^0 | 8.544170E-05 | 1.510110E-05 | 2.215690E-06 | -5.315500E-17 |
| x^2 y^2 | -2.992620E-04 | 2.030300E-05 | 3.864400E-04 | -1.659710E-16 |
| x^0 y^4 | 8.816440E-05 | -9.793160E-06 | -2.681640E-04 | -2.019540E-16 |
| x^4 y^1 | -1.338920E-18 | -1.701630E-17 | -2.811460E-17 | -1.610500E-05 |
| x^2 y^3 | -2.113950E-17 | -2.682620E-19 | -5.403920E-17 | -9.492190E-06 |
| x^0 y^5 | -3.770300E-18 | -5.364290E-20 | -3.885150E-18 | 1.248400E-06 |
| x^6 y^0 | -5.315080E-32 | -7.440430E-33 | -4.128990E-30 | -6.522990E-16 |
| x^4 y^2 | -5.669080E-31 | -4.667200E-32 | -4.126980E-29 | -1.281710E-06 |
| x^2 y^4 | -5.669080E-31 | -4.667200E-32 | -4.126980E-29 | 1.449260E-16 |
| x^0 y^6 | -7.288880E-32 | -4.167920E-33 | -4.322240E-30 | -1.429930E-08 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 7 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 9 | 0 | -3.3410982 | -10 | 0 | 0 | decenter first |
| 11 | 0 | -2.5901185 | -13.94 | 0 | 0 | decenter first |
| 13 | 0 | -3.2017222 | 6.06 | 0 | 0 | decenter first |
| 15 | 0 | -5.7395001 | -4.89 | 0 | 0 | decenter first |
| 17 | 0 | -23.0536675 | 20.11 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fx | focal length | x direction | -3.79933 | mm | 0.015 | printed | text, f2(90) and f2(0) |
| fy | focal length | y direction | -6.33205 | mm | 0.025 | printed | text, f2(90) and f2(0) |
| hx | image height in x | object height x = 1.35 mm | 15 | mm | 0.3 | printed | text, size of the screen: 4:3 and 50 mm diagonal |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The mirror that draws the picture stands in its middle position here. Turned by 5 degrees to
  either side it moves the light by 14.3 mm on the screen.
- The focal lengths are those of a thin bundle around the middle ray, in the two directions. The
  minus sign is the patent's: there is one intermediate image.
- The patent prints only "Fno 8". It is taken on the side of the light source, so the numerical
  aperture there is 1 / 16.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
