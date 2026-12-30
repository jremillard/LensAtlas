# Folded zoom lens with 4 freeform mirrors in glass blocks, 2.0x

- lens: US6426841B1/embodiment-7
- source: US6426841B1
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, off-axis conic with XY polynomial, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- focal_length_mm: 11.09
- half_field_deg: 23.4
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens from two blocks, each with two curved mirrors inside and curved faces where the light
goes in and out. The blocks and the stop move along one direction to zoom. The first block has a
layer of another plastic at its exit. By Canon, from the patent "Optical apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and an angle in the plane of the drawing, all
  from the middle of the stop. The angle turns counterclockwise, from z towards +y. The shifts,
  tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent gives a surface as z = A/B + the sum of C_mn, with C_02 for y²,
  C_21 for x²y and so on (the first number is the power of x, the second that of y).
- Off-axis conic: z = A / B, with A = (a+b) (y² cos² t + x²) and B = 2 a b cos t [1 + (b-a) y sin
  t / (2ab) + sqrt(1 + (b-a) y sin t / (ab) - y²/(ab) - (4ab cos² t + (a+b)² sin² t) x² / (4 a² b²
  cos² t))]. It is a piece of a conic with its two foci at the distances a and b from the vertex,
  seen from a point beside the axis. The sum of the coefficients times x^m y^n is added. The
  numbers a, b and t stand in the table of the coefficients.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 17, plane.

| position | d9 | d16 | entrance pupil diameter | half field (deg) | half field x (deg) | half field y (deg) |
|---|---|---|---|---|---|---|
| 1 | 5.72 | 4 | 2 | 23.4 | 14.5 | 19.1 |
| 2 | 2.57 | 8.9 | 3 | 16.1 | 9.8 | 13 |
| 3 | 1 | 13.77 | 4 | 12.2 | 7.4 | 9.8 |

Position 1 is the wide end, 3 the telephoto end. The half field is that of the corner, with the angles in x and y after it.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 1.54 | air | stop, surface 1 in the patent |
| 2 | sphere | -18.881 | 7 | 1.62 / 60.3 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -9.064815 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 8.1567701 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | -6.713 | 1 | 1.49171 / 57.4 | surface 5 in the patent |
| 9 | off-axis conic | infinity | d9 | air | surface 6 in the patent |
| 10 | sphere | 7.566 | 8.5 | 1.72315 / 46.43 | surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -8.6142015 | mirror | mirror inside the prism, surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 7.2504623 | mirror | mirror inside the prism, surface 9 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | 1527.382 | d16 | air | surface 10 in the patent |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 9 |
|---|---|
| a | -7.96324 |
| b | -7.96324 |
| t (deg) | 0 |
| x^4 y^0 | 6.615810E-04 |
| x^2 y^2 | 0.00132316 |
| x^0 y^4 | 6.615810E-04 |
| x^6 y^0 | -1.527590E-06 |
| x^4 y^2 | -4.582780E-06 |
| x^2 y^4 | -4.582780E-06 |
| x^0 y^6 | -1.527590E-06 |

| term | surface 4 | surface 6 | surface 12 | surface 14 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0186992 | -7.917800E-04 | -0.00757898 | 0.0204548 |
| x^0 y^2 | -0.0157004 | -2.254290E-04 | -0.00594491 | 0.0160992 |
| x^2 y^1 | -1.059980E-04 | 5.092870E-04 | -6.758410E-05 | 7.720490E-04 |
| x^0 y^3 | -9.586350E-05 | 3.637990E-04 | -1.398000E-04 | 6.029110E-04 |
| x^4 y^0 | -1.953010E-05 | -1.823140E-04 | 3.254140E-04 | 2.230880E-05 |
| x^2 y^2 | -2.168093E-05 | -2.351020E-04 | 5.798420E-04 | 5.490550E-05 |
| x^0 y^4 | -6.657160E-06 | -8.601090E-05 | 2.455000E-04 | 3.777550E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 5 | 0 | -4.2248822 | 0 | 0 | 0 | decenter first |
| 7 | 0 | -3.8035644 | 25 | 0 | 0 | decenter first |
| 11 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 13 | 0 | -4.0157231 | 0 | 0 | 0 | decenter first |
| 15 | 0 | -3.3809461 | 25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints an image size of 4 x 3 mm for this one, but the traced picture measures 7.4 x
  5.7 mm at the wide end and 7.5 x 5.7 mm at the other end. It is sharp, so 4 x 3 mm is probably
  half of the size.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.010 to
  0.019 mm (rms diameter), at the wide end.
- Focal length: the patent prints none for it. 11.09 mm was traced with a ray close to the middle
  ray at the wide end (in y it is 10.98 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
