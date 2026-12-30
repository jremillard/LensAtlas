# Lens with a curved mirror for a thin rear-projection television, example 3

- lens: US6690517B2/example-3
- source: US6690517B2
- example: Example 3
- type: projection
- elements: 13
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- wavelength_um: 0.58756
- reading: AI

## Description

The optics of a thin rear-projection television. A panel of 17 x 9.6 mm is pictured on a screen of
about 826 x 467 mm. A lens with 13 pieces of glass or plastic throws the light onto a flat mirror,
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): a point of the panel, in mm, in the axes of surface 1.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 9.842 from surface 1.
- Stop: surface 14, diameter 23.569.
- Aperture: 23.569 mm diameter at the stop.
- Fields, object height in mm as (x, y): (0, 0), (0, 4.8), (0, -4.8), (4.25, 4.8), (4.25, 0),
  (4.25, -4.8), (8.5, 4.8), (8.5, 0), (8.5, -4.8).
- Rays are aimed at the middle of the stop.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 36, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 35 | 1.5168 / 64.199 | first face of the glass block at the panel, surface 1 in the patent |
| 2 | sphere | infinity | 14.283 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | sphere | -152.335 | 5.456 | 1.7985 / 22.6 | surface 3 in the patent |
| 5 | sphere | -74.243 | 0.876 | air | surface 4 in the patent |
| 6 | sphere | 88.216 | 7.115 | 1.7985 / 22.6 | surface 5 in the patent |
| 7 | sphere | -164.239 | 29.861 | air | surface 6 in the patent |
| 8 | sphere | -157.747 | 1.42 | 1.84719 / 25.617 | surface 7 in the patent |
| 9 | sphere | 30.384 | 5.778 | 1.48749 / 70.447 | surface 8 in the patent |
| 10 | sphere | -146.737 | 1.169 | air | surface 9 in the patent |
| 11 | sphere | 79.274 | 6.844 | 1.80302 / 44.655 | surface 10 in the patent |
| 12 | sphere | -25.484 | 10.774 | 1.79841 / 22.6 | surface 11 in the patent |
| 13 | sphere | 156.712 | 3.432 | air | surface 12 in the patent |
| 14 | sphere | infinity | 52.664 | air | stop, surface 13 in the patent |
| 15 | sphere | -67.472 | 11.34 | 1.71191 / 27.567 | surface 14 in the patent |
| 16 | sphere | -50.953 | 1.231 | air | surface 15 in the patent |
| 17 | sphere | 99.005 | 14.486 | 1.66131 / 40.702 | surface 16 in the patent |
| 18 | sphere | -184.967 | 1.252 | air | surface 17 in the patent |
| 19 | sphere | 62.875 | 25.809 | 1.849 / 33.38 | surface 18 in the patent |
| 20 | sphere | 54.318 | 10.495 | air | surface 19 in the patent |
| 21 | sphere | -107.429 | 2.962 | 1.85 / 40.04 | surface 20 in the patent |
| 22 | sphere | 68.357 | 17.644 | air | surface 21 in the patent |
| 23 | sphere | -25.867 | 2.984 | 1.4914 / 59.927 | surface 22 in the patent |
| 24 | even asphere | -30.608 | 30.029 | air | surface 23 in the patent |
| 25 | coordinate break |  | 0 |  |  |
| 26 | sphere | infinity | -50.4612612 | mirror | flat mirror, surface 24 in the patent |
| 27 | coordinate break |  | 0 |  |  |
| 28 | sphere | 61.332 | -2.57 | 1.4914 / 59.927 | surface 25 in the patent |
| 29 | coordinate break |  | 0 |  |  |
| 30 | even asphere | 206.494 | -94.093 | air | surface 26 in the patent |
| 31 | coordinate break |  | 0 |  |  |
| 32 | XY polynomial | -133.804 | 236.0979689 | mirror | curved mirror, surface 27 in the patent |
| 33 | coordinate break |  | 0 |  |  |
| 34 | sphere | infinity | -224.8370956 | mirror | flat mirror, surface 28 in the patent |
| 35 | coordinate break |  | 0 |  |  |
| 36 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 24 | 0 | 2.144650E-06 | 6.718610E-10 | 4.320500E-13 |
| 30 | 0 | 1.275180E-06 | -1.671030E-10 | 2.619790E-14 |

| term | surface 32 |
|---|---|
| K | -1.0724 |
| x^2 y^0 | 0.0019959 |
| x^0 y^2 | 0.0024902 |
| x^2 y^1 | 9.879000E-06 |
| x^0 y^3 | 6.582900E-06 |
| x^4 y^0 | 4.908900E-08 |
| x^2 y^2 | 8.384900E-09 |
| x^0 y^4 | 9.271100E-09 |
| x^4 y^1 | -5.857000E-10 |
| x^2 y^3 | -2.583800E-10 |
| x^0 y^5 | -7.720100E-11 |
| x^6 y^0 | -2.820900E-12 |
| x^4 y^2 | 2.451800E-12 |
| x^2 y^4 | -5.131000E-12 |
| x^0 y^6 | -3.919000E-12 |
| x^6 y^1 | 2.789700E-14 |
| x^4 y^3 | -4.539400E-14 |
| x^2 y^5 | 6.794400E-14 |
| x^0 y^7 | 2.076200E-14 |
| x^8 y^0 | 8.976000E-17 |
| x^4 y^4 | 4.396500E-16 |
| x^0 y^8 | 8.288000E-17 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 8.254 | 0 | 0 | 0 | decenter first |
| 25 | 0 | 0 | 0 | 45 | 0 | decenter first |
| 27 | -50.4612612 | -0.956 | 0 | 45 | 0 | decenter first |
| 29 | -0.004 | 0 | 0 | 0 | 0 | decenter first |
| 31 | 0.004 | 50.306 | -10.344 | 0 | 0 | decenter first |
| 33 | 0 | 152.7351213 | 9.389 | 0 | 0 | decenter first |
| 35 | 0 | 166.9235741 | 0.955 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y_mid | y of the ray through the middle of the stop, from the printed middle of the screen | object point (0, 0) | 0 | mm | 1 | printed | place of the last surface in the table |
| op1_op2 | way of the light from the last lens surface before the flat mirror to the curved mirror, divided by the way from the curved mirror to the screen | object point (0, 0), middle of the stop | 0.375 |  | 0.075 | printed | condition (3): more than 0.30, less than 0.45 |
| la_lt | distance of the middle of the picture from the middle of the panel along y, divided by the height of the picture | object points (0, 0), (0, 4.8) and (0, -4.8), middle of the stop | 0.815 |  | 0.115 | printed | condition (2): more than 0.70, less than 0.93 |

## Printed but not compared

- Spot diagrams and drawings of the distortion in figures of the patent.

## Notes

- The field points are the points P1 to P9 of the patent. The system is symmetrical, so points
  with -x give the mirrored picture.
- Check: light from each of the listed points that fills the stop meets on the image within 0.196
  to 0.492 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
