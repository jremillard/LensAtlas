# Viewfinder with four freeform mirrors in a block, about 0.38x

- lens: US6166859A/example-1
- source: US6166859A
- example: Numerical Example 1, in text.md
- type: viewfinder
- elements: 2
- surfaces: sphere, even asphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 17.8
- wavelength_um: 0.58756
- reading: AI

## Description

The viewfinder of a camera. The light goes through a block with four curved mirrors inside, off
two flat mirrors and through an eyepiece lens to the eye. The mirrors are tilted and have no axis
of symmetry, only a plane. The path of the light crosses itself twice, which makes the block
small. There are two pictures inside, so the view is upright. By Canon, from the patent
"Viewfinder optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the distance from surface to surface along the middle ray and the angle of each
  surface against the ray that arrives, in the plane of the drawing, counterclockwise. The shifts,
  tilts and distances here were calculated from these numbers.
- Off-axis conic: z = A / B, with A = (a+b) (y² cos² t + x²) and B = 2 a b cos t [1 + (b-a) y sin
  t / (2ab) + sqrt(1 + (b-a) y sin t / (ab) - y²/(ab) - (4ab cos² t + (a+b)² sin² t) x² / (4 a² b²
  cos² t))]. It is a piece of a conic with its two foci at the distances a and b from the vertex,
  seen from a point beside the axis. The sum of the coefficients times x^m y^n is added. The
  numbers a, b and t stand in the table of the coefficients.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10), (0, -10), (15, 0), (15, 10), (15, -10).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.208 | air | stop, surface 1 in the patent |
| 2 | sphere | 184 | 9.4432 | 1.49171 / 57.4 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | off-axis conic | infinity | -7.8519598 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | off-axis conic | infinity | 20.3992601 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | off-axis conic | infinity | -7.7549524 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | off-axis conic | infinity | 8.4996917 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | 23.127 | 3.894 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity | -2.7577164 | mirror | surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | infinity | 11.28 | air | surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity | -4.2426407 | mirror | surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | even asphere | 27.633 | 2.35 | 1.49171 / 57.4 | surface 11 in the patent |
| 21 | sphere | -13.366 | 15 | air | surface 12 in the patent |
| 22 | sphere | infinity |  |  | place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 20 | 0.10253 | -8.468900E-05 | -2.018100E-07 |

| term | surface 4 | surface 6 | surface 8 | surface 10 |
|---|---|---|---|---|
| a | -38.62495 | -7.217611 | -7.922675 | 20.40983 |
| b | -16.90674 | 5.444547 | 11.19595 | 68.80892 |
| t (deg) | 18.445 | 42.66 | -17.379 | -25.368 |
| x^2 y^1 | -2.999100E-04 | -0.0010573 | 5.988600E-05 | -5.738600E-05 |
| x^0 y^3 | -2.397400E-04 | -5.120500E-04 | 6.466500E-05 | -9.390200E-06 |
| x^4 y^0 | 1.521900E-05 | -4.076400E-05 | -3.392200E-06 | 1.059700E-05 |
| x^2 y^2 | 1.212300E-04 | -3.830500E-05 | 4.655700E-05 | 5.031300E-05 |
| x^0 y^4 | 2.569900E-05 | -5.251800E-06 | 1.274500E-05 | 1.500000E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -22.5 | 0 | 0 | decenter first |
| 5 | 0 | -3.2523882 | -45 | 0 | 0 | decenter first |
| 7 | 0 | 8.4496502 | 0 | 0 | 0 | decenter first |
| 9 | 0 | 3.2122065 | 45 | 0 | 0 | decenter first |
| 11 | 0 | -3.5206876 | 22.5 | 0 | 0 | decenter first |
| 13 | 0 | 0 | 45 | 0 | 0 | decenter first |
| 15 | 0 | 2.7577164 | -135 | 0 | 0 | decenter first |
| 17 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 19 | 0 | -4.2426407 | 135 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the last surface, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | the table: all distances are measured along this ray |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- In this patent a and b are not lengths, as in other patents of Canon, but one over the lengths.
  Read as lengths, no light gets through; read this way, parallel light leaves parallel in x and
  y. The table here lists the lengths.
- The z axis of the second and the fourth curved mirror points against the light, as the axes do
  in the patents of Canon that print angles against a fixed direction. Of all the choices only
  this one gives parallel light in both directions.
- Check: a parallel beam of 2 mm diameter leaves parallel within 0.1 to 0.3 degrees for all
  fields. Traced magnification: 0.38 in x and y. The patent prints neither the magnification nor
  the field; the fields and the beam here are only for drawings and tests.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
