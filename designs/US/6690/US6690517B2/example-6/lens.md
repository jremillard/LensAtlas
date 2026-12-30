# Lens with a curved mirror for a thin rear-projection television, example 6

- lens: US6690517B2/example-6
- source: US6690517B2
- example: Example 6
- type: projection
- elements: 12
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

The optics of a thin rear-projection television. A panel of 15.69 x 8.916 mm is pictured on a
screen of about 1119 x 638 mm. A lens with 12 pieces of glass or plastic throws the light onto a
flat mirror, which turns it towards a curved mirror. The curved mirror bends outwards, so it
widens the picture, and its shape has no axis of symmetry. It also straightens the picture, which
arrives on the screen from below. A last flat mirror folds the way once more. By Minolta, from the
patent "Tilt projection optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives the place (XDE, YDE, ZDE) and the tilts (ADE, BDE, CDE) of the groups in the
  axes of its surface 1. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent writes C(m,n) for the coefficient of x^m y^n.
- Field (x, y): a point of the panel, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 13.076 from surface 1.
- Stop: surface 15, diameter 36.374.
- Aperture: 36.374 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.458), (0, -4.458), (3.923, 4.458), (3.923,
  0), (3.923, -4.458), (7.845, 4.458), (7.845, 0), (7.845, -4.458).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 34, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25 | 1.5168 / 64.199 | first face of the glass block at the panel, surface 1 in the patent |
| 2 | sphere | infinity | 28.491 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | -212.523 | 15 | 1.7985 / 22.6 | surface 3 in the patent |
| 5 | sphere | -91.328 | 5.073 | air | surface 4 in the patent |
| 6 | sphere | 101.658 | 8.253 | 1.7985 / 22.6 | surface 5 in the patent |
| 7 | sphere | -337.336 | 37.063 | air | surface 6 in the patent |
| 8 | sphere | -181.84 | 3 | 1.78478 / 24.944 | surface 7 in the patent |
| 9 | sphere | 42.09 | 0.1 | air | surface 8 in the patent |
| 10 | sphere | 41.613 | 8.86 | 1.4931 / 83.576 | surface 9 in the patent |
| 11 | sphere | -174.263 | 0.1 | air | surface 10 in the patent |
| 12 | sphere | 85.332 | 9.083 | 1.7545 / 51.57 | surface 11 in the patent |
| 13 | sphere | -48.862 | 3.002 | 1.81404 / 22.995 | surface 12 in the patent |
| 14 | sphere | 298.705 | 11.664 | air | surface 13 in the patent |
| 15 | sphere | infinity | 100.036 | air | stop, surface 14 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | -1597.872 | 8.173 | 1.84683 / 24.32 | surface 15 in the patent |
| 18 | sphere | -114.156 | 0.1 | air | surface 16 in the patent |
| 19 | sphere | 63.694 | 15 | 1.85 / 40.04 | surface 17 in the patent |
| 20 | sphere | 287.502 | 18.405 | air | surface 18 in the patent |
| 21 | coordinate break |  | 0 |  |  |
| 22 | sphere | -296.867 | 3.03 | 1.67434 / 28.109 | surface 19 in the patent |
| 23 | sphere | 37.151 | 18.59 | air | surface 20 in the patent |
| 24 | sphere | -32.12 | 3 | 1.48749 / 70.44 | surface 21 in the patent |
| 25 | sphere | 348.721 | 23.977 | air | surface 22 in the patent |
| 26 | XY polynomial | -116.234 | 15 | 1.4927 / 57.491 | surface 23 in the patent |
| 27 | sphere | -61.57 | 58 | air | surface 24 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | -121.6223664 | mirror | flat mirror, surface 25 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | XY polynomial | -29.074 | 211.5587269 | mirror | curved mirror, surface 26 in the patent |
| 32 | coordinate break |  | 0 |  |  |
| 33 | sphere | infinity | -250 | mirror | flat mirror, surface 27 in the patent |
| 34 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 26 | surface 31 |
|---|---|---|
| K | 0 | -1.0702 |
| x^0 y^1 | 0.0039445 | -0.18285 |
| x^2 y^0 | -1.357000E-05 | 0.013106 |
| x^0 y^2 | -3.494100E-05 | 0.012815 |
| x^2 y^1 | 6.503100E-06 | 5.093800E-06 |
| x^0 y^3 | 1.284400E-05 | 7.885000E-06 |
| x^4 y^0 | 3.130100E-07 | -7.833900E-08 |
| x^2 y^2 | 1.745200E-07 | -3.216600E-07 |
| x^0 y^4 | -8.450400E-07 | -2.841300E-07 |
| x^4 y^1 | -2.925100E-09 | -2.202700E-09 |
| x^2 y^3 | 3.892800E-09 | -1.028100E-09 |
| x^0 y^5 | 5.769000E-08 | 1.706500E-09 |
| x^6 y^0 | 1.882700E-10 | -5.039800E-12 |
| x^4 y^2 | 1.204800E-09 | 3.097000E-11 |
| x^2 y^4 | 8.723500E-10 | 1.738000E-11 |
| x^0 y^6 | -1.605200E-09 | -1.504000E-11 |
| x^6 y^1 | -5.161200E-12 | 1.131200E-13 |
| x^4 y^3 | -2.246300E-11 | -1.220700E-13 |
| x^2 y^5 | -7.446900E-12 | -2.722400E-14 |
| x^0 y^7 | 3.156000E-11 | 1.017900E-13 |
| x^8 y^0 | 9.545300E-15 | 1.359000E-16 |
| x^6 y^2 | -7.050600E-14 | -6.090700E-16 |
| x^4 y^4 | 2.461800E-14 | 1.319200E-16 |
| x^2 y^6 | -9.635700E-14 | -8.756000E-17 |
| x^0 y^8 | -2.681900E-13 | -2.627500E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.387 | 0 | 0 | 0 | decenter first |
| 16 | 0 | -0.352 | 0 | 0 | 0 | decenter first |
| 21 | 0 | -0.334 | 0 | 0 | 0 | decenter first |
| 28 | 0 | 0 | 0 | 45 | 0 | decenter first |
| 30 | -121.6223664 | 0 | 14.3654576 | 44.0901146 | -10.1041111 | decenter first |
| 32 | 0 | 38.3132495 | -10.265 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| op1_op2 | way of the light from the last lens surface before the flat mirror to the curved mirror, divided by the way from the curved mirror to the screen | object point (0, 0), middle of the stop | 0.375 |  | 0.075 | printed | condition (3): more than 0.30, less than 0.45 |
| la_lt | distance of the middle of the picture from the middle of the panel along y, divided by the height of the picture | object points (0, 0), (0, 4.458) and (0, -4.458), middle of the stop | 0.815 |  | 0.115 | printed | condition (2): more than 0.70, less than 0.93 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The table puts the last plane at the height of the lens. The middle of the picture lies 552 mm
  above that point. Seen from the panel it is then as high as condition (2) of the patent asks.
- The field points are the points P1 to P9 of the patent. The system is symmetrical, so points
  with -x give the mirrored picture.
- Check: light from each of the listed points that fills the stop meets on the image within 0.543
  to 1.193 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
