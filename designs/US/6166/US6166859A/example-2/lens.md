# Viewfinder with four freeform mirrors in a block, about 0.46x

- lens: US6166859A/example-2
- source: US6166859A
- example: Numerical Example 2, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere, even asphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 12.7
- wavelength_um: 0.58756
- reading: AI

## Description

The viewfinder of a camera. The light goes through two small lenses, then through a block with
four curved mirrors inside, whose curved last face is the eyepiece. The mirrors are tilted and
have no axis of symmetry, only a plane. The path of the light crosses itself twice, which makes
the block small. There are two pictures inside, so the view is upright. By Canon, from the patent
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 8), (0, -8), (10, 0), (10, 8), (10, -8).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image plane: none, the light leaves parallel.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.9235 | air | stop, surface 1 in the patent |
| 2 | even asphere | 6.6862 | 3.4107 | 1.49171 / 57.4 | surface 2 in the patent |
| 3 | even asphere | -7.7823 | 3.5691 | air | surface 3 in the patent |
| 4 | sphere | 8.9166 | 3.6056 | air | surface 4 in the patent |
| 5 | sphere | infinity | 0 | 1.49171 / 57.4 | surface 5 in the patent |
| 6 | sphere | infinity | 13 | 1.49171 / 57.4 | surface 6 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | off-axis conic | infinity | -9.2387953 | mirror | mirror inside the prism, surface 7 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | off-axis conic | infinity | 22.1731088 | mirror | mirror inside the prism, surface 8 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | off-axis conic | infinity | -9.2387953 | mirror | mirror inside the prism, surface 9 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | off-axis conic | infinity | 14.7820725 | mirror | mirror inside the prism, surface 10 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | even asphere | -7.1802 | 10 | air | surface 11 in the patent |
| 17 | sphere | infinity |  |  | place of the eye |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 1.8434 | -4.162900E-04 | 1.411500E-04 | -6.643700E-06 |
| 3 | 0.084054 | 0.0013923 | -1.210400E-04 | 3.085800E-05 |
| 16 | -5.0661 | -0.0013552 | 2.611500E-05 | -3.109500E-07 |

| term | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|
| a | 8.570449 | -732.1716 | 53.7779 | 3.45937 |
| b | -6.769106 | 14.09225 | -7.676954 | -3.010325 |
| t (deg) | -3951.1 | -22.148 | 22.5 | -18.445 |
| x^2 y^1 | -0.0014653 | 8.153400E-05 | -9.472900E-04 | 0.0067608 |
| x^0 y^3 | 0.0014104 | 4.483900E-04 | -5.009200E-04 | -0.0028376 |
| x^4 y^0 | 9.074800E-06 | 2.342000E-05 | -5.736600E-04 | -7.159700E-04 |
| x^2 y^2 | 2.757000E-04 | 6.057000E-05 | 7.427400E-04 | -0.001131 |
| x^0 y^4 | 8.952500E-05 | 2.993400E-05 | -2.511700E-05 | 3.159400E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 7 | 0 | 0 | 22.5 | 0 | 0 | decenter first |
| 9 | 0 | 3.8268343 | 45 | 0 | 0 | decenter first |
| 11 | 0 | -9.1844024 | 0 | 0 | 0 | decenter first |
| 13 | 0 | -3.8268343 | -45 | 0 | 0 | decenter first |
| 15 | 0 | 6.1229349 | -22.5 | 0 | 0 | decenter first |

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
  fields. Traced magnification: 0.44 in x and 0.47 in y. The patent prints neither the
  magnification nor the field; the fields and the beam here are only for drawings and tests.
- The angle t of surface 7 is printed as -3.9511E+03 degrees, eleven full turns more than 8.9
  degrees. It works as printed.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
