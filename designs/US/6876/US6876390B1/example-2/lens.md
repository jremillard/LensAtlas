# Folded camera lens with freeform prisms, 4.72 mm, F/3.3

- lens: US6876390B1/example-2
- source: US6876390B1
- example: Example 2, in text.md
- type: camera lens, folded
- elements: 4
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 4.72
- f_number: 3.3
- half_field_deg: 38.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. Two prisms stand one behind the other. The
stop is in front. By Olympus, from the patent "Image-forming optical system".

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

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter 1.41.
- Fields, field angle in deg as (x, y): (0, 0), (0, 25.5), (0, -25.5), (32.7, 0), (32.7, 25.5),
  (32.7, -25.5).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -0.19 | 2 | 1.5254 / 55.8 | surface 1 in the patent |
| 2 | sphere | 5.32 | 2.32 | air | surface 2 in the patent |
| 3 | sphere | infinity | 0.2 | air | stop, surface 3 in the patent |
| 4 | XY polynomial | infinity | 2.11 | 1.5254 / 55.8 | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -1.6276889 | mirror | mirror inside the prism, surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 2.6475284 | mirror | mirror inside the prism, surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 0.5299121 | air | surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 2.5536565 | 1.5254 / 55.8 | surface 8 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | -3.9886955 | mirror | mirror inside the prism, surface 9 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | 1.8402792 | mirror | mirror inside the prism, surface 10 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity | 0.1 | air | surface 11 in the patent |
| 19 | sphere | infinity | 0.55 | 1.5163 / 64.1 | surface 12 in the patent |
| 20 | sphere | infinity | 0.7 | air | surface 13 in the patent |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | -5.3042e+12 | 3.226300E-04 | 9.440700E-06 |

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 | surface 16 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.094601 | 0.007006 | -0.010899 | 0.007006 | -0.036243 | -0.050002 | -0.036243 |
| x^0 y^2 | 0.094063 | 0.0034313 | -0.011224 | 0.0034313 | -0.016563 | -0.041129 | -0.016563 |
| x^2 y^1 |  | 4.408600E-04 | 0.0024936 | 4.408600E-04 | -0.0022006 | 3.493600E-04 | -0.0022006 |
| x^0 y^3 |  | 4.118100E-04 | 0.0027277 | 4.118100E-04 | -0.0015026 | 1.804400E-04 | -0.0015026 |
| x^4 y^0 |  | 3.846700E-04 | 1.460200E-05 | 3.846700E-04 | 2.460600E-04 | -1.181700E-04 | 2.460600E-04 |
| x^2 y^2 |  | -8.775000E-06 | -3.170600E-04 | -8.775000E-06 | -9.115000E-05 | -2.335800E-04 | -9.115000E-05 |
| x^0 y^4 |  | 2.393900E-05 | 6.535800E-05 | 2.393900E-05 | -6.446300E-05 | -4.867600E-05 | -6.446300E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 57.89 | 0 | 0 | decenter first |
| 7 | 0 | 2.5798312 | 27.97 | 0 | 0 | decenter first |
| 9 | 0 | -1.5150885 | -27.97 | 0 | 0 | decenter first |
| 11 | 0 | 6.3378303 | -2.5 | 0 | 0 | decenter first |
| 13 | 0 | -3.6941763 | 27.99 | 0 | 0 | decenter first |
| 15 | 0 | 2.0635912 | -27.99 | 0 | 0 | decenter first |
| 17 | 0 | 2.6666407 | -55.39 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_x | focal length in x | H / sin of the angle between the ray at height H and the axial ray behind the system, H = 1 mm | 4.72 | mm | 0.047 | printed | text, table of the values of the conditions |
| f_y | focal length in y | the same in y | 4.62 | mm | 0.046 | printed | text, table of the values of the conditions |
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (32.7, 0) | 2.7 | mm | 0.14 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 25.5) | 2.0 | mm | 0.16 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.008 to
  0.037 mm (rms diameter).
- Focal length: the patent prints Fx = 4.72 mm and Fy = 4.62 mm. Traced with a ray close to the
  axial ray they are 4.72 mm and 4.62 mm.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
