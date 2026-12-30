# Eyepiece for a head-worn display with a freeform prism, 20.5 mm, 40 x 30.57 degrees

- lens: US6028709A/example-1
- source: US6028709A
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 20.55
- half_field_deg: 24.5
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
- Fields, field angle in deg as (x, y): (0, 0), (0, 15.285), (0, -15.285), (20, 0), (20, 15.285),
  (20, -15.285).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.093 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 8.8553809 | 1.5254 / 56.25 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -16.9249415 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 8.0081871 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 3.4101842 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0051041 | -0.009921 | -0.0051041 | -0.029724 |
| x^0 y^2 | -0.0038165 | -0.0071431 | -0.0038165 | -0.019854 |
| x^2 y^1 | -6.632300E-05 | 1.445100E-05 | -6.632300E-05 | 6.926300E-04 |
| x^0 y^3 | -2.526600E-04 | -2.443300E-05 | -2.526600E-04 | -9.898100E-05 |
| x^4 y^0 | -4.368700E-06 | 1.122400E-07 | -4.368700E-06 | 4.444800E-05 |
| x^2 y^2 | -6.005300E-07 | 2.081200E-06 | -6.005300E-07 | 1.053800E-04 |
| x^0 y^4 | -7.215900E-06 | -1.619500E-06 | -7.215900E-06 | -4.674800E-05 |
| x^4 y^1 | -2.879500E-07 | -1.456300E-07 | -2.879500E-07 | -2.464700E-06 |
| x^2 y^3 | -3.074700E-08 | -1.039900E-07 | -3.074700E-08 | -2.651200E-06 |
| x^0 y^5 | -6.153900E-08 | 1.030900E-07 | -6.153900E-08 | 2.049400E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 18.093 | -7.31 | 0 | 0 | decenter first |
| 4 | 0 | -19.0556178 | 28.73 | 0 | 0 | decenter first |
| 6 | 0 | 12.4531399 | -28.73 | 0 | 0 | decenter first |
| 8 | 0 | 1.9105853 | -52.97 | 0 | 0 | decenter first |
| 10 | 0 | -0.348158 | 14.41 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.029 to
  0.119 mm (rms diameter).
- Focal length: the patent prints none for this example. 20.55 mm was traced with a ray close to
  the axial ray (in y it is 20.20 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
