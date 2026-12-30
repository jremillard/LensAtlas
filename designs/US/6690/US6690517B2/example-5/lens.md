# Lens with a curved mirror for a thin rear-projection television, example 5

- lens: US6690517B2/example-5
- source: US6690517B2
- example: Example 5
- type: projection
- elements: 11
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

The optics of a thin rear-projection television. A panel of 17 x 9.6 mm is pictured on a screen of
about 827 x 468 mm. A lens with 11 pieces of glass or plastic throws the light onto a flat mirror,
which turns it towards a curved mirror. The curved mirror bends outwards, so it widens the
picture, and its shape has no axis of symmetry. It also straightens the picture, which arrives on
the screen from below. A last flat mirror folds the way once more. By Minolta, from the patent
"Tilt projection optical system".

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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ + A12 r¹² + A14 r¹⁴, with c =
  1/radius.
- Field (x, y): a point of the panel, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 9.5 from surface 1.
- Stop: surface 13, diameter 18.97.
- Aperture: 18.97 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.8), (0, -4.8), (4.25, 4.8), (4.25, 0),
  (4.25, -4.8), (8.5, 4.8), (8.5, 0), (8.5, -4.8).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 31, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 36 | 1.80518 / 25.432 | first face of the glass block at the panel, surface 1 in the patent |
| 2 | sphere | infinity | 4 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | 136.535 | 7.5 | 1.7985 / 22.6 | surface 3 in the patent |
| 5 | sphere | -79.913 | 10.037 | air | surface 4 in the patent |
| 6 | sphere | 28.099 | 10 | 1.4931 / 83.576 | surface 5 in the patent |
| 7 | sphere | 133.356 | 4.174 | air | surface 6 in the patent |
| 8 | sphere | 41.808 | 5 | 1.4927 / 57.491 | surface 7 in the patent |
| 9 | even asphere | 21.252 | 8 | air | surface 8 in the patent |
| 10 | sphere | -32.642 | 3 | 1.76965 / 25.27 | surface 9 in the patent |
| 11 | sphere | 20.462 | 10 | 1.7545 / 51.57 | surface 10 in the patent |
| 12 | sphere | -29.292 | 0.1 | air | surface 11 in the patent |
| 13 | sphere | infinity | 1.974 | air | stop, surface 12 in the patent |
| 14 | sphere | -23.89 | 3 | 1.70811 / 26.154 | surface 13 in the patent |
| 15 | sphere | -41.62 | 33.362 | air | surface 14 in the patent |
| 16 | sphere | -161.757 | 9 | 1.84932 / 35.188 | surface 15 in the patent |
| 17 | sphere | -47.765 | 0.966 | air | surface 16 in the patent |
| 18 | sphere | 70.575 | 10 | 1.7545 / 51.57 | surface 17 in the patent |
| 19 | sphere | 255.425 | 2.414 | air | surface 18 in the patent |
| 20 | sphere | 37.159 | 10 | 1.85 / 40.04 | surface 19 in the patent |
| 21 | sphere | 27.689 | 16.973 | air | surface 20 in the patent |
| 22 | sphere | -31.377 | 5 | 1.4927 / 57.491 | surface 21 in the patent |
| 23 | XY polynomial | 103.368 | 35 | air | surface 22 in the patent |
| 24 | coordinate break |  | 0 |  |  |
| 25 | sphere | infinity | -120.2081528 | mirror | flat mirror, surface 23 in the patent |
| 26 | coordinate break |  | 0 |  |  |
| 27 | XY polynomial | -271.305 | 221.1052962 | mirror | curved mirror, surface 24 in the patent |
| 28 | coordinate break |  | 0 |  |  |
| 29 | sphere | infinity | -240 | mirror | flat mirror, surface 25 in the patent |
| 30 | coordinate break |  | 0 |  |  |
| 31 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | 0 | 1.006290E-05 | 2.546920E-08 | -2.510050E-11 | 1.531560E-12 | -8.263400E-15 | 2.127170E-17 |

| term | surface 23 | surface 27 |
|---|---|---|
| K | 0 | -0.86243 |
| x^0 y^1 | -0.0016293 | 0.047937 |
| x^2 y^0 | 0.0014426 | -8.279200E-04 |
| x^0 y^2 | 0.0014218 | -6.537700E-04 |
| x^2 y^1 | -4.254000E-07 | 9.620300E-06 |
| x^0 y^3 | -1.089100E-06 | -8.282200E-08 |
| x^4 y^0 | -2.236900E-06 | 1.646800E-07 |
| x^2 y^2 | -3.869500E-06 | 1.600600E-07 |
| x^0 y^4 | -1.913900E-06 | 4.678300E-07 |
| x^4 y^1 | -9.845800E-09 | -1.882200E-09 |
| x^2 y^3 | -1.803800E-08 | 6.920300E-10 |
| x^0 y^5 | -1.721500E-08 | -1.044400E-08 |
| x^6 y^0 | -4.312400E-10 | -2.114500E-11 |
| x^4 y^2 | -5.367300E-09 | 3.604300E-12 |
| x^2 y^4 | -8.796900E-09 | -5.724200E-11 |
| x^0 y^6 | -1.173400E-09 | 1.513400E-10 |
| x^6 y^1 | 2.525500E-11 | 3.609200E-13 |
| x^4 y^3 | 4.535100E-10 | -3.194500E-14 |
| x^2 y^5 | 5.650200E-10 | 6.498100E-13 |
| x^0 y^7 | 5.484400E-11 | -1.372500E-12 |
| x^8 y^0 | -6.749400E-13 | 3.183000E-15 |
| x^6 y^2 | 3.099400E-12 | -3.935500E-15 |
| x^4 y^4 | -1.306000E-11 | -1.171300E-15 |
| x^2 y^6 | -9.251400E-12 | -2.247100E-15 |
| x^0 y^8 | -5.047400E-13 | 5.694300E-15 |
| x^8 y^1 |  | -3.616200E-17 |
| x^6 y^3 |  | 1.331600E-17 |
| x^4 y^5 |  | 6.120400E-17 |
| x^2 y^7 |  | -2.028700E-17 |
| x^0 y^9 |  | 7.426800E-18 |
| x^10 y^0 |  | -2.443800E-19 |
| x^8 y^2 |  | 5.348000E-19 |
| x^6 y^4 |  | -2.470800E-19 |
| x^4 y^6 |  | -3.633700E-19 |
| x^2 y^8 |  | 1.729100E-19 |
| x^0 y^10 |  | -1.087600E-19 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 7.241 | 0 | 0 | 0 | decenter first |
| 24 | 0 | 0 | 0 | 45 | 0 | decenter first |
| 26 | -120.2081528 | 10.285 | -8.0080242 | 44.7192756 | 5.6532787 | decenter first |
| 28 | 0 | 151.7260472 | 5.681 | 0 | 0 | decenter first |
| 30 | 0 | 162.747 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_mid | y of the ray through the middle of the stop, from the printed middle of the screen | object point (0, 0) | 0 | mm | 1 | printed | place of the last surface in the table |
| op1_op2 | way of the light from the last lens surface before the flat mirror to the curved mirror, divided by the way from the curved mirror to the screen | object point (0, 0), middle of the stop | 0.375 |  | 0.075 | printed | condition (3): more than 0.30, less than 0.45 |
| la_lt | distance of the middle of the picture from the middle of the panel along y, divided by the height of the picture | object points (0, 0), (0, 4.8) and (0, -4.8), middle of the stop | 0.815 |  | 0.115 | printed | condition (2): more than 0.70, less than 0.93 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- Printed C(6,4) of the second mirror: 2.4708 x 10^-19. Used: -2.4708 x 10^-19. With the printed
  sign one corner of the picture is moved by 160 mm and blurred by 40 mm, with the changed one it
  is a sharp rectangle everywhere. No other change of one number does that.
- The field points are the points P1 to P9 of the patent. The system is symmetrical, so points
  with -x give the mirrored picture.
- Check: light from each of the listed points that fills the stop meets on the image within 0.183
  to 0.520 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
