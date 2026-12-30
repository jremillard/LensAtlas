# Eyepiece for a head-worn display with a freeform prism, 29.39 mm

- lens: US6104539A/example-3
- source: US6104539A
- example: Example 3, in text.md
- type: headset eyepiece
- elements: 1
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 29.39
- half_field_deg: 17.0
- wavelength_um: 0.58756
- reading: AI

## Description

An eyepiece for a display worn on the head. One plastic prism with free curved faces folds the
light and works as the magnifier, and the light source for the display can shine through the same
prism. The table runs backwards, from the eye to the display. By Olympus, from the patent
"Decentered prism optical system".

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
  with c = 1/radius. The patent numbers the coefficients C_2 (constant), C_3 (y), C_4 (x), C_5
  (y²), C_6 (yx), C_7 (x²), C_8 (y³) and so on.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰, with c =
  1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of -1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 10.4), (0, -10.4), (13.8, 0), (13.8, 10.4),
  (13.8, -10.4).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 21.162 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | even asphere | -130.063 | 12.5029131 | 1.4922 / 57.5 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -16.2565101 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | even asphere | -130.063 | 8.6425614 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 5.1254636 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 200 | air | surface 6 in the patent |
| 12 | sphere | infinity | -200 | air | stop, surface 7 in the patent |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 7.921000E-06 | -1.483000E-08 | 1.334000E-11 |
| 7 | 0 | 7.921000E-06 | -1.483000E-08 | 1.334000E-11 |

| term | surface 5 | surface 9 |
|---|---|---|
| K | 0 | 0 |
| x^2 y^0 | -0.0082972 | 0.016026 |
| x^0 y^2 | -0.0078521 | 0.0054375 |
| x^2 y^1 | -1.402200E-05 | -0.0022446 |
| x^4 y^0 | 6.555800E-07 | -9.640100E-05 |
| x^2 y^2 | 6.096700E-06 | -9.668400E-04 |
| x^0 y^4 | 1.375000E-06 | -5.130200E-05 |
| x^4 y^1 | -1.143000E-07 | 6.405100E-05 |
| x^2 y^3 | 4.799800E-07 | 3.150500E-05 |
| x^4 y^2 | -1.916900E-08 | 6.380900E-06 |
| x^2 y^4 | 1.864500E-08 | 5.882000E-06 |
| x^6 y^1 | 8.094800E-10 | -4.320300E-07 |
| x^4 y^3 | -1.106200E-09 | -5.166300E-07 |
| x^2 y^5 | -2.038300E-09 | -1.221900E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 8.622 | -15 | 0 | 0 | decenter first |
| 4 | 0 | -11.340407 | 26.59 | 0 | 0 | decenter first |
| 6 | 0 | 4.5446174 | -26.59 | 0 | 0 | decenter first |
| 8 | 0 | 7.8320098 | -53.74 | 0 | 0 | decenter first |
| 10 | 0 | -1.6068587 | 17.26 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.014 to
  0.226 mm (rms diameter).
- Focal length: the text prints 25 mm for every example. For this example 29.39 mm was traced with a
  ray close to the axial ray (in y it is 29.95 mm).
- A face that is used more than once has a row for each pass.
- The distance of the object is negative, as printed: the user sees a virtual picture in front of
  the eye, so the light traced backwards from the eye runs together towards a point behind surface
  1.
- Fields: the patent prints an image height of 18 mm and no angle. Read as the diagonal of a 4:3
  display, it gives the angles used here with the traced focal length.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
