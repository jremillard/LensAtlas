# Eyepiece for a head-worn display with a freeform prism, 25.67 mm

- lens: US6396639B1/example-3
- source: US6396639B1
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 25.67
- half_field_deg: 13.7
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a reflecting display worn on the head. One plastic prism with free curved faces
folds the light and works as the magnifier. The lamp side of the patent is left out here. The
table runs backwards, from the eye to the display. By Olympus, from the patent "Viewing optical
system and image display apparatus using the same".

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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 8.3), (0, -8.3), (11, 0), (11, 8.3), (11,
  -8.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 29.92 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -123.45 | 8.9013218 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -8.2220825 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -123.45 | 7.123082 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 1.0538785 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 4.405905 | 1.5163 / 64.1 | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | 2.9427139 | air | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 24.441 | -2.716000E-06 | -1.634000E-08 |
| 7 | 24.441 | -2.716000E-06 | -1.634000E-08 |

| term | surface 5 | surface 9 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.0095216 | -4.354300E-04 |
| x^0 y^2 | -0.0095181 | -0.0089975 |
| x^2 y^1 | -4.557800E-05 | -5.454900E-04 |
| x^0 y^3 | -3.754700E-05 | -0.0025114 |
| x^4 y^0 | 9.581800E-07 | -2.689600E-04 |
| x^2 y^2 | -8.032800E-06 | -3.173000E-05 |
| x^0 y^4 | -4.431900E-06 | -2.419300E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.13 | -4.34 | 0 | 0 | decenter first |
| 4 | 0 | 0.0766133 | 22.04 | 0 | 0 | decenter first |
| 6 | 0 | -3.4112694 | -22.04 | 0 | 0 | decenter first |
| 8 | 0 | 14.7031222 | -32.6 | 0 | 0 | decenter first |
| 10 | 0 | 1.5347117 | -15.84 | 0 | 0 | decenter first |
| 12 | 0 | 1.0109407 | -30.08 | 0 | 0 | decenter first |
| 14 | 0 | -2.3323239 | 29.81 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.027 | printed | place of the image in the table |
| height_x | image height in x | (11, 0) | 4.8 | mm | 0.38 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 8.3) | 3.6 | mm | 0.29 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.023 to
  0.154 mm (rms diameter).
- Focal length: the patent prints none for this example. 25.67 mm was traced with a ray close to
  the axial ray (in y it is 24.10 mm).
- A face that is used more than once has a row for each pass.
- The distance of the object is negative, as printed: the user sees a virtual picture in front of
  the eye, so the light traced backwards from the eye runs together towards a point behind surface
  1.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
