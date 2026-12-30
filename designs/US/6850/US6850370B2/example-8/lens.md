# Folded camera lens, two prisms with four freeform mirrors, 3.24 mm, 52.6 x 40.6 degrees

- lens: US6850370B2/example-8
- source: US6850370B2
- example: Example 8, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 3.24
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in two blocks of plastic, each with two curved mirrors inside and curved faces where
the light goes in and out. The mirrors are tilted and have no axis of symmetry, only a plane. The
path of the light crosses itself in two triangles, which makes the lens very small. There is a
picture in the middle of the path. By Olympus, from the patent "Image-forming optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles. The shifts, tilts and
  distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 1.15.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.3), (0, -20.3), (26.3, 0), (26.3, 20.3),
  (26.3, -20.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.1 | air | stop, surface 1 in the patent |
| 2 | sphere | infinity | 0 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 5.54 | 1.4924 / 57.6 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -3.1160569 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | 6.2313506 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 0 | air | surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | infinity | 1.08 | air | surface 7 in the patent |
| 13 | sphere | infinity | 0 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 6.501714 | 1.4924 / 57.6 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -2.7344144 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 5.1402728 | mirror | mirror inside the prism, surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | XY polynomial | infinity | 0 | air | surface 12 in the patent |
| 22 | coordinate break |  | 0 |  |  |
| 23 | sphere | infinity | 2.05 | air | surface 13 in the patent |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 15 | surface 17 | surface 19 | surface 21 |
|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.04694 | -0.038851 | 0.015483 | -0.042258 | -0.049187 | -0.027971 | 0.028295 | 0.12536 |
| x^0 y^2 | -0.054801 | -0.045014 | 0.0058148 | -0.16036 | -0.083739 | -0.029992 | 0.009254 | 0.0068961 |
| x^2 y^1 | 0.024076 | -2.080000E-04 | 0.007204 | -0.043143 | -0.046136 | -0.0011174 | 9.153300E-04 | -0.07096 |
| x^0 y^3 | -0.025017 | -0.0013013 | -0.0010978 | -2.064300E-04 | -0.023379 | -1.373800E-05 | 0.0012919 | -0.0085531 |
| x^4 y^0 | 0.0076467 | -5.510900E-05 | -2.507400E-04 | 0.0029217 | 1.633000E-04 | 9.637300E-05 | 6.107100E-05 | 0.024529 |
| x^2 y^2 | 0.024375 | -4.117500E-05 | 7.106400E-04 | 0.0029462 | -0.0032823 | 3.977900E-05 | -5.172200E-05 | -0.0098519 |
| x^0 y^4 | -0.0026368 | -4.341300E-05 | -4.001900E-04 | -7.652700E-04 | 0.0012878 | 3.164700E-05 | 1.665400E-04 | 3.014300E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 11.36 | 0 | 0 | decenter first |
| 5 | 0 | 0.74 | -30.35 | 0 | 0 | decenter first |
| 7 | 0 | -1.3042581 | -49.31 | 0 | 0 | decenter first |
| 9 | 0 | 3.1191137 | -37.5 | 0 | 0 | decenter first |
| 11 | 0 | 0 | 16.47 | 0 | 0 | decenter first |
| 14 | 0 | 0 | -4.88 | 0 | 0 | decenter first |
| 16 | 0 | -0.3744525 | -24.34 | 0 | 0 | decenter first |
| 18 | 0 | -1.4267017 | -55.11 | 0 | 0 | decenter first |
| 20 | 0 | 2.6809692 | -29.21 | 0 | 0 | decenter first |
| 22 | 0 | 0 | 2.54 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.03 | printed | the table |
| height_x | image height in x | (26.3, 0) | 1.6 | mm | 0.06 | printed | text, image height and field angle of all examples |
| height_y | image height in y, mean of the two sides | (0, 20.3) and (0, -20.3) | 1.2 | mm | 0.05 | printed | text, image height and field angle of all examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent says that all places count from surface 2. They do not: the middle ray then misses
  the mirrors. Surfaces 4 to 7 count from the tilted axes of surface 3, and surfaces 9 to 13 from
  surface 8 as printed. With this the middle ray meets every printed point within 0.01 mm.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.007 to
  0.020 mm (rms diameter).
- The text prints one focal length for all examples, 3.24 mm. Traced close to the middle ray it is
  3.30 mm in x and 3.29 mm in y.
- The patent prints the distance of the object as -1000, counted against the light. It is read as
  an object 1 m in front of the lens.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
