# Eyepiece of a head-mounted display, freeform prism, 37 degrees wide, example 3

- lens: US6034823A/example-3
- source: US6034823A
- example: Example 3, in text.md
- type: eyepiece for a head-mounted display, freeform prism
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 22.5
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece by Olympus for a display worn on the head, traced from the eye to the small display. A
plastic prism has three faces. The face next to the eye lets the light in and later reflects it
inside. The far face is a freeform mirror, and the light leaves through the third face to the
display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.8), (0, -13.8), (18.5, 0), (18.5, 13.8),
  (18.5, -13.8).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 25.582 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -131.243 | 9.4530437 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.8363432 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | -131.243 | 2.3880169 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 2.4988218 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 5 | surface 9 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.0092053 | -0.017671 |
| x^0 y^2 | -0.0089284 | -0.0049779 |
| x^2 y^1 | 4.226200E-05 | 0.0027601 |
| x^0 y^3 | 3.822900E-05 | -7.301500E-04 |
| x^4 y^0 | -1.952000E-06 | 2.387700E-04 |
| x^2 y^2 | -1.303100E-06 | -3.490400E-04 |
| x^0 y^4 | -7.222300E-07 | -1.668900E-04 |
| x^4 y^1 | -1.176800E-07 | -1.755000E-05 |
| x^2 y^3 | -3.687000E-08 | -2.626500E-05 |
| x^0 y^5 | 1.127100E-07 |  |
| x^6 y^0 | 3.460600E-09 | -1.109000E-06 |
| x^4 y^2 | -7.776300E-09 | 3.732000E-06 |
| x^2 y^4 | -6.716600E-09 | -4.706500E-07 |
| x^0 y^6 | 1.627600E-09 |  |
| x^6 y^1 | -1.869800E-10 | 1.683000E-07 |
| x^4 y^3 | -1.818900E-10 | 2.435500E-07 |
| x^2 y^5 | 2.907700E-10 | -1.026000E-07 |
| x^0 y^7 | -2.451500E-10 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 8.065 | -15 | 0 | 0 | decenter first |
| 4 | 0 | -9.4392628 | 28.88 | 0 | 0 | decenter first |
| 6 | 0 | 3.6997312 | -28.88 | 0 | 0 | decenter first |
| 8 | 0 | 11.8911157 | -77.24 | 0 | 0 | decenter first |
| 10 | 0 | -9.1616682 | 34.56 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays were traced to the image for all fields with the printed pupil. They meet within
  0.029 to 0.197 mm (rms diameter).
- Focal length: not printed. It was calculated from rays close to the axis: 20.4 mm in the plane
  of the drawing (y) and 19.8 mm across it (x).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
