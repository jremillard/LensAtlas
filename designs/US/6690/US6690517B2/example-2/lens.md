# Lens with a curved mirror for a thin rear-projection television, example 2

- lens: US6690517B2/example-2
- source: US6690517B2
- example: Example 2
- type: projection
- elements: 14
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

The optics of a thin rear-projection television. A panel of 15.69 x 8.916 mm is pictured on a
screen of about 1131 x 641 mm. A lens with 14 pieces of glass or plastic throws the light onto a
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

- Object at a distance of 9.034 from surface 1.
- Stop: surface 14, diameter 35.776.
- Aperture: 35.776 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.458), (0, -4.458), (3.923, 4.458), (3.923,
  0), (3.923, -4.458), (7.845, 4.458), (7.845, 0), (7.845, -4.458).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 35, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35 | 1.5168 / 64.199 | first face of the glass block at the panel, surface 1 in the patent |
| 2 | sphere | infinity | 8 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | -124.304 | 15 | 1.84666 / 23.82 | surface 3 in the patent |
| 5 | sphere | -78.008 | 7.976 | air | surface 4 in the patent |
| 6 | sphere | 129.978 | 9.5 | 1.7985 / 22.6 | surface 5 in the patent |
| 7 | sphere | -134.564 | 43.634 | air | surface 6 in the patent |
| 8 | sphere | -64.381 | 3 | 1.84563 / 23.794 | surface 7 in the patent |
| 9 | sphere | 66.462 | 9.2 | 1.48749 / 70.447 | surface 8 in the patent |
| 10 | sphere | -72.787 | 0.1 | air | surface 9 in the patent |
| 11 | sphere | 141.179 | 9.2 | 1.7545 / 51.57 | surface 10 in the patent |
| 12 | sphere | -36.331 | 3 | 1.76026 / 23.878 | surface 11 in the patent |
| 13 | sphere | -354.83 | 0.1 | air | surface 12 in the patent |
| 14 | sphere | infinity | 101.294 | air | stop, surface 13 in the patent |
| 15 | sphere | -576.5 | 10 | 1.7985 / 22.6 | surface 14 in the patent |
| 16 | sphere | -114.448 | 0.1 | air | surface 15 in the patent |
| 17 | sphere | 105.343 | 12 | 1.80683 / 44.219 | surface 16 in the patent |
| 18 | sphere | 681.514 | 29.335 | air | surface 17 in the patent |
| 19 | sphere | 53.589 | 13.372 | 1.85 / 40.04 | surface 18 in the patent |
| 20 | sphere | 40.687 | 14.351 | air | surface 19 in the patent |
| 21 | sphere | -55.714 | 4 | 1.77268 / 32.537 | surface 20 in the patent |
| 22 | sphere | 69.967 | 22.058 | air | surface 21 in the patent |
| 23 | sphere | -29.217 | 5 | 1.7545 / 51.57 | surface 22 in the patent |
| 24 | sphere | -72.564 | 0.94 | air | surface 23 in the patent |
| 25 | sphere | -179.539 | 24.2 | 1.4931 / 83.576 | surface 24 in the patent |
| 26 | sphere | -51.309 | 0.1 | air | surface 25 in the patent |
| 27 | sphere | -160.153 | 10.51 | 1.7545 / 51.57 | surface 26 in the patent |
| 28 | sphere | -95.833 | 52 | air | surface 27 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | sphere | infinity | -125.8650071 | mirror | flat mirror, surface 28 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | XY polynomial | -46.883 | 203.7905462 | mirror | curved mirror, surface 29 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | sphere | infinity | -250 | mirror | flat mirror, surface 30 in the patent |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 32 |
|---|---|
| K | -1.3269 |
| x^0 y^1 | -0.35062 |
| x^2 y^0 | 0.0062489 |
| x^0 y^2 | 0.0063717 |
| x^2 y^1 | -2.234400E-07 |
| x^0 y^3 | -1.972000E-05 |
| x^4 y^0 | -1.012400E-07 |
| x^2 y^2 | -4.476200E-07 |
| x^0 y^4 | 5.694200E-08 |
| x^4 y^1 | -2.251700E-10 |
| x^2 y^3 | 5.167100E-09 |
| x^0 y^5 | -4.238800E-10 |
| x^6 y^0 | -3.192900E-13 |
| x^4 y^2 | 2.065600E-11 |
| x^2 y^4 | -3.283000E-11 |
| x^0 y^6 | 7.284600E-12 |
| x^6 y^1 | 6.460300E-15 |
| x^4 y^3 | -1.755900E-13 |
| x^2 y^5 | 6.983500E-14 |
| x^0 y^7 | -7.311400E-14 |
| x^8 y^0 | 1.471300E-16 |
| x^6 y^2 | -9.875900E-17 |
| x^4 y^4 | 4.742000E-16 |
| x^2 y^6 | 2.074400E-16 |
| x^0 y^8 | 2.550200E-16 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.74 | 0 | 0 | 0 | decenter first |
| 29 | 0 | 0 | 0 | 45 | 0 | decenter first |
| 31 | -125.8650071 | 0 | 25.4296093 | 42.0856185 | -17.6759406 | decenter first |
| 33 | 0 | 68.5157886 | -18.583 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| op1_op2 | way of the light from the last lens surface before the flat mirror to the curved mirror, divided by the way from the curved mirror to the screen | object point (0, 0), middle of the stop | 0.375 |  | 0.075 | printed | condition (3): more than 0.30, less than 0.45 |
| la_lt | distance of the middle of the picture from the middle of the panel along y, divided by the height of the picture | object points (0, 0), (0, 4.458) and (0, -4.458), middle of the stop | 0.815 |  | 0.115 | printed | condition (2): more than 0.70, less than 0.93 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- Printed C(0,6) of the second mirror: 72846 x 10^-12, a number without its decimal point. Used:
  7.2846 x 10^-12. With it the picture is sharp.
- The table puts the last plane at the height of the lens. The middle of the picture lies 551 mm
  above that point. Seen from the panel it is then as high as condition (2) of the patent asks.
- The field points are the points P1 to P9 of the patent. The system is symmetrical, so points
  with -x give the mirrored picture.
- Check: light from each of the listed points that fills the stop meets on the image within 0.501
  to 1.184 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
