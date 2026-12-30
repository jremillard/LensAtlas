# Eyepiece for a head-worn display with a freeform prism, 27.2 mm, 60 x 46.8 degrees

- lens: US5886824A/example-4
- source: US5886824A
- example: Example 4, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 27.23
- half_field_deg: 35.8
- wavelength_um: 0.58756
- reading: AI

## Description

A plastic prism whose faces have different curves in x and y, and a small display. The light is
thrown to and fro inside the prism, so the display can sit close to the head. A lens stands
between the eye and the prism. By Olympus, from the patent "Image display apparatus".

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 23.4), (0, -23.4), (30, 0), (30, 23.4), (30,
  -23.4).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 14, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 18.566 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | sphere | -56.07 | 6.256 | 1.62 / 60.3 | surface 2 in the patent |
| 4 | sphere | -41.629 | -9.5026493 | air | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 10.7257311 | 1.4922 / 57.5 | surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -13.713491 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 13.7378702 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | 3.0003398 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 6 | surface 8 | surface 10 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^0 y^0 | 2.3629 | 2.5412 | 2.3629 |
| x^0 y^1 | -0.090571 | -0.040891 | -0.090571 |
| x^2 y^0 | -0.0054783 | -0.008077 | -0.0054783 |
| x^0 y^2 | -0.0038114 | -0.0076425 | -0.0038114 |
| x^2 y^1 | 7.900400E-05 | 3.452200E-07 | 7.900400E-05 |
| x^0 y^3 | 8.095100E-05 | 5.658700E-06 | 8.095100E-05 |
| x^4 y^0 | -1.298500E-06 | -1.176800E-06 | -1.298500E-06 |
| x^2 y^2 | -5.031500E-06 | -2.562500E-06 | -5.031500E-06 |
| x^0 y^4 | 6.306200E-08 | 7.751200E-08 | 6.306200E-08 |
| x^4 y^1 | 1.401000E-07 | -1.853200E-08 | 1.401000E-07 |
| x^2 y^3 | -1.504000E-07 | -5.121300E-08 | -1.504000E-07 |
| x^0 y^5 | 2.872900E-08 | 4.618500E-09 | 2.872900E-08 |
| x^6 y^0 | 1.642600E-09 | 3.746400E-10 | 1.642600E-09 |
| x^4 y^2 | 7.028800E-09 | 2.420100E-09 | 7.028800E-09 |
| x^2 y^4 | 1.150200E-08 | -1.345600E-09 | 1.150200E-08 |
| x^0 y^6 | 8.712100E-10 | 1.218000E-09 | 8.712100E-10 |
| x^6 y^1 | -5.153900E-11 | 7.223100E-11 | -5.153900E-11 |
| x^4 y^3 | -4.400100E-10 | -3.967900E-11 | -4.400100E-10 |
| x^2 y^5 | -9.381000E-11 | -6.106700E-11 | -9.381000E-11 |
| x^0 y^7 | -1.274000E-10 | 3.631200E-11 | -1.274000E-10 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 20 | -20.86 | 0 | 0 | decenter first |
| 5 | 0 | -24.0920704 | 40.82 | 0 | 0 | decenter first |
| 7 | 0 | 8.5701795 | -35.89 | 0 | 0 | decenter first |
| 9 | 0 | -0.6553235 | 35.89 | 0 | 0 | decenter first |
| 11 | 0 | -14.9068206 | 50.44 | 0 | 0 | decenter first |
| 13 | 0 | -2.7381225 | -0.07 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.069 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.007 to
  0.093 mm (rms diameter).
- Focal length: the patent prints none for this example. 27.23 mm was traced with a ray close to
  the axial ray (in y it is 32.16 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
