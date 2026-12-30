# Eyepiece for a head-worn display with a freeform prism, 21.3 mm, 42 x 32.12 degrees

- lens: US6028709A/example-4
- source: US6028709A
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 21.3
- half_field_deg: 25.6
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism with free curved faces, and a small display. The light is thrown to and fro inside
the prism, so the display can sit close to the head. The faces are shaped so that straight lines
stay straight in the picture. By Olympus, from the patent "Image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of a surface as shift Y, distance Z from surface 1 and tilt. Where it
  gives no Z, the distance behind the surface before counts along the axis of the pupil. The
  shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 16.06), (0, -16.06), (21, 0), (21, 16.06),
  (21, -16.06).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.617 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 11.1253254 | 1.5254 / 56.25 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -15.3942707 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 8.288736 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 2.2359163 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0057432 | -0.010108 | -0.0057432 | -0.041701 |
| x^0 y^2 | 0.0023063 | -0.0052034 | 0.0023063 | -0.020125 |
| x^2 y^1 | -1.861100E-04 | -3.867400E-05 | -1.861100E-04 | -0.0017714 |
| x^0 y^3 | -1.270800E-04 | -1.460700E-04 | -1.270800E-04 | -0.0019065 |
| x^4 y^0 | 4.194700E-06 | 8.311300E-07 | 4.194700E-06 | 1.312800E-04 |
| x^2 y^2 | 5.115300E-06 | 6.118700E-06 | 5.115300E-06 | 3.004500E-04 |
| x^0 y^4 | -7.388600E-06 | 5.832300E-07 | -7.388600E-06 | -3.060700E-05 |
| x^4 y^1 | -2.437300E-07 | -8.217000E-08 | -2.437300E-07 | 3.344800E-06 |
| x^2 y^3 | 4.734800E-07 | 1.013800E-07 | 4.734800E-07 | 1.247000E-05 |
| x^0 y^5 | -2.899500E-07 | 1.146900E-07 | -2.899500E-07 | -4.576100E-06 |
| x^6 y^0 | -7.419800E-09 | 3.207800E-09 | -7.419800E-09 | -3.629800E-07 |
| x^4 y^2 | -1.187300E-08 | -6.088600E-09 | -1.187300E-08 | -9.156600E-07 |
| x^2 y^4 | 8.581100E-09 | -9.558700E-09 | 8.581100E-09 | -4.247300E-07 |
| x^0 y^6 | -4.720900E-09 | 5.934700E-09 | -4.720900E-09 | -3.854900E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 12.33 | -4.14 | 0 | 0 | decenter first |
| 4 | 0 | -12.5870235 | 24.93 | 0 | 0 | decenter first |
| 6 | 0 | 6.7247643 | -24.93 | 0 | 0 | decenter first |
| 8 | 0 | 9.6006566 | -42.21 | 0 | 0 | decenter first |
| 10 | 0 | 0.3957379 | 0.4 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.046 to
  0.193 mm (rms diameter).
- Focal length: the patent prints none for this example. 21.3 mm was traced with a ray close to
  the axial ray (in y it is 18.74 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
