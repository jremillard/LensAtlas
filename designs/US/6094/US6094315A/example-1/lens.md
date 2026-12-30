# Folded camera lens with freeform prisms, 5.5 mm

- lens: US6094315A/example-1
- source: US6094315A
- example: Example 1, in text.md
- type: camera lens, folded
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 5.5
- half_field_deg: 31.5
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. Two prisms stand one behind the other with
the stop between them. By Olympus, from the patent "Image-forming optical system".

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
- Stop: surface 11.
- Entrance pupil diameter 1.78.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.2), (0, -20.2), (26.1, 0), (26.1, 20.2),
  (26.1, -20.2).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 25, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.09 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 4.8846475 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -7.2213836 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 4.2131759 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | -45.38 | 4.8727787 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 1 | air | stop, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 2.5307691 | 1.4924 / 57.6 | surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -3.7636461 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 1.8236558 | mirror | mirror inside the prism, surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | 6.58 | 1.3097306 | air | surface 10 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | 3.92 | 1.5163 / 64.1 | surface 11 in the patent |
| 22 | sphere | infinity | 1.6 | air | surface 12 in the patent |
| 23 | sphere | infinity | 0.75 | 1.4875 / 70.2 | surface 13 in the patent |
| 24 | sphere | infinity | 1.21 | air | surface 14 in the patent |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.014613 | 0.036928 | 0.014613 | -0.010642 | -0.027459 | -0.010642 |
| x^0 y^2 | 0.0062245 | 0.031729 | 0.0062245 | -7.942700E-04 | -0.020524 | -7.942700E-04 |
| x^2 y^1 | -3.053200E-05 | 8.760700E-04 | -3.053200E-05 | 0.0015773 | 5.446000E-04 | 0.0015773 |
| x^0 y^3 | -2.982600E-04 | -0.00128 | -2.982600E-04 | -3.721400E-06 | 1.016800E-04 | -3.721400E-06 |
| x^4 y^0 | -1.081300E-05 | 1.156500E-04 | -1.081300E-05 | 2.307800E-05 | -1.119600E-05 | 2.307800E-05 |
| x^2 y^2 | -1.057700E-04 | -3.884500E-04 | -1.057700E-04 | -4.196200E-04 | -1.792900E-04 | -4.196200E-04 |
| x^0 y^4 | 8.095400E-06 | 2.013300E-04 | 8.095400E-06 | -1.971400E-05 | -3.528000E-05 | -1.971400E-05 |
| x^4 y^1 | 5.238000E-06 | 3.089400E-05 | 5.238000E-06 | 3.807500E-06 | 3.839800E-06 | 3.807500E-06 |
| x^2 y^3 | -1.607600E-06 | -5.545700E-06 | -1.607600E-06 | 2.049300E-05 | -1.729100E-05 | 2.049300E-05 |
| x^0 y^5 | -7.270300E-07 | -1.827900E-05 | -7.270300E-07 | 9.901200E-07 | -2.575200E-06 | 9.901200E-07 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 5.17 | -14.73 | 0 | 0 | decenter first |
| 4 | 0 | -6.0405148 | 29.41 | 0 | 0 | decenter first |
| 6 | 0 | 2.8634278 | -29.41 | 0 | 0 | decenter first |
| 8 | 0 | 5.2099663 | -42.69 | 0 | 0 | decenter first |
| 10 | 0 | 1.0845405 | -12.51 | 0 | 0 | decenter first |
| 12 | 0 | -2.33 | 19.55 | 0 | 0 | decenter first |
| 14 | 0 | 3.0634797 | -31.73 | 0 | 0 | decenter first |
| 16 | 0 | -1.2746247 | 31.73 | 0 | 0 | decenter first |
| 18 | 0 | -2.2069843 | 50.46 | 0 | 0 | decenter first |
| 20 | 0 | 0.0024055 | -0.08 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.1, 0) | 2.5 | mm | 0.12 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.2) | 1.8 | mm | 0.14 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.008 to
  0.024 mm (rms diameter).
- Focal length: the text says once for each example that the focal length corresponds to 5 mm. For
  this example 5.5 mm was traced with a ray close to the axial ray (in y it is 5.30 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
