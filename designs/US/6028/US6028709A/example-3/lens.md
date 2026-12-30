# Eyepiece for a head-worn display with a freeform prism, 22.8 mm, 35 x 26.6 degrees

- lens: US6028709A/example-3
- source: US6028709A
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 22.81
- half_field_deg: 21.5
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 13.3), (0, -13.3), (17.5, 0), (17.5, 13.3),
  (17.5, -13.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 32.516 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 9.1865241 | 1.5254 / 56.25 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.2096179 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 8.1726092 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 4.5713062 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0028674 | -0.0086196 | -0.0028674 | -0.010317 |
| x^0 y^2 | -0.0032633 | -0.0084065 | -0.0032633 | -0.019502 |
| x^2 y^1 | 4.488000E-05 | 3.154400E-05 | 4.488000E-05 | 0.0014647 |
| x^0 y^3 | -1.802800E-05 | 2.663500E-05 | -1.802800E-05 | 9.272100E-04 |
| x^4 y^0 | -1.769500E-06 | -6.537000E-07 | -1.769500E-06 |  |
| x^2 y^2 | 3.353200E-06 |  | 3.353200E-06 |  |
| x^0 y^4 | 5.905300E-07 | -9.234200E-07 | 5.905300E-07 | 2.340500E-05 |
| x^4 y^1 | -1.960400E-07 | -2.729500E-08 | -1.960400E-07 | -4.509400E-06 |
| x^2 y^3 | -1.025500E-07 | -4.590600E-08 | -1.025500E-07 | -1.056000E-05 |
| x^0 y^5 | -7.273700E-08 | -3.731700E-08 | -7.273700E-08 | -7.566000E-06 |
| x^6 y^0 | -1.391700E-09 | -1.703400E-09 | -1.391700E-09 | 1.809800E-07 |
| x^4 y^2 | -5.691700E-09 | -2.463700E-09 | -5.691700E-09 | 3.765700E-07 |
| x^2 y^4 | -6.686600E-09 | -2.376600E-09 | -6.686600E-09 | 6.039800E-07 |
| x^0 y^6 | -1.508000E-09 | 4.944300E-09 | -1.508000E-09 | 1.159700E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 6.449 | -15.84 | 0 | 0 | decenter first |
| 4 | 0 | -8.4971356 | 30.11 | 0 | 0 | decenter first |
| 6 | 0 | 2.7420375 | -30.11 | 0 | 0 | decenter first |
| 8 | 0 | 12.1423436 | -64.47 | 0 | 0 | decenter first |
| 10 | 0 | -1.7769215 | 24.09 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.051 to
  0.097 mm (rms diameter).
- Focal length: the patent prints none for this example. 22.81 mm was traced with a ray close to
  the axial ray (in y it is 23.21 mm).
- A face that is used more than once has a row for each pass.
- Sharpness: the lens is probably made for a picture 1 m in front of the eye. With it the spots
  measure 0.023 mm on average, with an object at infinity 0.072 mm. The patent does not print an
  object distance.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
