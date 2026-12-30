# Eyepiece for a head-worn display with freeform prisms, 24 mm

- lens: US6501602B2/example-6
- source: US6501602B2
- example: Example 6, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 24
- half_field_deg: 12.4
- wavelength_um: 0.58756
- reading: AI

## Description

Two plastic prisms with free curved faces and one small display for both eyes. The light path is
not in one plane: it turns sideways as well. By Olympus, from the patent "Image display apparatus
having three-dimensionally decentered optical path".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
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

- Object at a distance of -1000 from surface 1. It is a virtual one: the light runs towards it.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 7.5), (0, -7.5), (10, 0), (10, 7.5), (10,
  -7.5), (-10, 0), (-10, 7.5), (-10, -7.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 26.4 | air | stop, surface 1 in the patent |
| 2 | even asphere | -261.65 | 26.01 | 1.5254 / 56.2 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -19.8262643 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 36.0101884 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 0.4679795 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | -18.574022 | 1.5254 / 56.2 | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 11.7730276 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | -18.741407 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 1.84 | air | surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -1.899900E-06 | 3.742800E-09 |

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 | surface 16 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0048078 | 0.0026486 | -0.020759 | -0.01452 | 0.0067525 | -0.011971 | -0.017334 |
| x^1 y^1 | 5.757500E-04 | 5.909900E-04 | -0.0087557 | -0.0017299 | 7.242000E-04 | -2.206500E-04 |  |
| x^0 y^2 | -0.0038492 | 0.0037158 | -0.033552 | -0.0074708 | 0.0074663 | -0.0072646 | -0.013492 |
| x^3 y^0 | -3.901100E-06 | -1.459700E-06 | -0.001928 | 0.0024272 | 2.932200E-06 | 1.672800E-05 |  |
| x^2 y^1 | 5.052200E-06 | -1.277900E-06 | -6.295100E-04 | -2.778100E-04 | 8.321800E-05 | -5.322100E-05 |  |
| x^1 y^2 | -5.502300E-06 | -2.645900E-06 | 1.275000E-04 | 2.232000E-04 | 5.584500E-06 | 9.080500E-05 |  |
| x^0 y^3 | 3.094700E-06 | 5.630200E-06 | 2.028600E-06 | 4.169300E-04 | 1.659500E-05 | -1.166500E-04 |  |
| x^4 y^0 | 2.296000E-07 | -1.617300E-07 | -1.082100E-04 | 1.645600E-04 | -1.460600E-05 | -9.618900E-06 |  |
| x^3 y^1 | -3.128700E-07 | -1.015400E-06 |  | -7.606700E-07 | 4.491800E-06 | -5.783300E-06 |  |
| x^2 y^2 | -9.616900E-07 | -2.572600E-07 | 5.567400E-06 | 1.065400E-04 | -1.779600E-06 | 5.145900E-06 |  |
| x^1 y^3 | -2.521300E-07 | -8.871000E-07 |  | -2.822200E-05 | -7.250500E-07 | 6.842300E-07 |  |
| x^0 y^4 | 2.295800E-08 | -3.390700E-07 | -4.362000E-05 | 2.984000E-05 | -1.527000E-06 | -2.217600E-06 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -25.36 | -1.93 | 0 | decenter first |
| 5 | 0.6626574 | -9.3983792 | -44.4453614 | 2.1883437 | 1.3514463 | decenter first |
| 7 | 2.8312178 | 12.4125678 | -9.3043417 | 10.6706858 | -0.133624 | decenter first |
| 9 | -0.0847526 | 0.1221155 | 176.0010398 | -6.7189957 | 0.8362489 | decenter first |
| 11 | -3.5245544 | -2.3197032 | 17.5572751 | 9.2598724 | -5.4489549 | decenter first |
| 13 | 0.0027583 | -5.3157984 | 45.5568524 | 8.976378 | -5.761696 | decenter first |
| 15 | -4.4016894 | 7.0262503 | -159.1285575 | 3.074546 | -1.1715736 | decenter first |
| 17 | 0 | 0 | 0 | 0 | -4.66 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (10, 0) | 4.47 | mm | 0.22 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 7.5) | 3.358 | mm | 0.17 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The table of the surfaces calls surface 4 ASS2. It is the free-form surface FFS2 of the list.
- Misprint: the patent prints the angle beta of surface 8 (displacement 7) as 3.29. With it the
  picture is sharp but lies 4.8 mm beside the display. With -3.29 it is in the middle, so this is
  used. No other single change does this.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.002 to
  0.050 mm (rms diameter).
- Focal length: the patent prints none for this example. 24 mm was traced with a ray close to the
  axial ray (in y it is 25.37 mm).
- The table gives an object distance of -1000: the display is seen as a virtual picture 1 m in
  front of the eye. In the table here, which runs from the eye to the display, the light therefore
  comes to surface 1 as if it ran together towards that picture.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
