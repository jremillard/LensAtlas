# Eyepiece for a head-worn display with a freeform prism, 22.4 mm

- lens: US6130784A/example-2-eyepiece
- source: US6130784A
- example: Numerical example 2, eyepiece optical system, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 22.4
- half_field_deg: 22.6
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism with free curved faces folds the
light and works as the magnifier. It looks at a picture in the air that a relay lens makes of the
display. The table runs backwards, from the eye to the picture in the air.  By Olympus, from the
patent "Resolution enhancing image display apparatus".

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 14), (0, -14), (18.5, 0), (18.5, 14), (18.5,
  -14).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 27.68 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 8.1807391 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -12.0751631 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 6.7099885 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 4.6741744 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | -0.0057927 | -0.01072 | -0.0057927 |
| x^0 y^2 | -0.0062474 | -0.010023 | -0.0062474 |
| x^2 y^1 | -2.320500E-05 | -8.830100E-07 | -2.320500E-05 |
| x^0 y^3 | -1.482600E-04 | -1.094100E-05 | -1.482600E-04 |
| x^4 y^0 | 1.164500E-06 | -1.303300E-06 | 1.164500E-06 |
| x^2 y^2 | 5.083200E-06 | -3.463500E-06 | 5.083200E-06 |
| x^0 y^4 | 3.367500E-06 | 1.020600E-06 | 3.367500E-06 |
| x^4 y^1 | 5.311300E-08 | 1.051400E-08 | 5.311300E-08 |
| x^2 y^3 | 1.432200E-07 | -8.640500E-08 | 1.432200E-07 |
| x^0 y^5 | 1.293200E-07 | -1.470400E-07 | 1.293200E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 8.33 | -12.79 | 0 | 0 | decenter first |
| 4 | 0 | -9.9478645 | 30.21 | 0 | 0 | decenter first |
| 6 | 0 | 4.4805062 | -30.21 | 0 | 0 | decenter first |
| 8 | 0 | 8.1466898 | -58.39 | 0 | 0 | decenter first |
| 10 | 0 | -0.9742142 | 15.69 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.044 to
  0.232 mm (rms diameter).
- Focal length: the patent prints none for this example. 22.4 mm was traced with a ray close to
  the axial ray (in y it is 27.97 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
