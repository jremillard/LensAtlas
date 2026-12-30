# Folded camera lens with 5 freeform mirrors, 40 x 30.6 degrees

- lens: US6097550A/embodiment-1
- source: US6097550A
- example: embodiment 1
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- half_field_deg: 24.5
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block. The light goes in through a front face, is thrown to and fro by five
curved mirrors inside, and goes out through a last face. The mirrors are tilted and have no axis
of symmetry, only a plane. By Canon, from the patent "Optical system and image taking apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place (Y, Z) and the tilt of every surface in the axes of the first one,
  with Z along the light that comes in. It counts tilts counterclockwise, with z to the right and
  y up. The shifts, tilts and distances here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent calls the coefficients C_mn, with C_02 for y², C_20 for x², C_21
  for x²y and so on.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1, diameter 2.4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20), (0, -20), (15.3, 0), (15.3, 20), (15.3,
  -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 4 | air | stop, surface 1 in the patent |
| 2 | sphere | 30 | 8 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -9.0379394 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 7.5537986 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -8.4527691 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 8.3780485 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -6.443534 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | -7.111 | -7.99 | air | surface 8 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.0401047 | -0.0795634 | -0.0324327 | -0.0177019 | -0.0235731 |
| x^0 y^2 | -0.0307235 | -0.0074808 | -0.0136607 | -0.00370863 | -0.0224609 |
| x^2 y^1 | -3.472600E-04 | -0.00376394 | -7.221590E-04 | -0.00320916 | -9.509020E-04 |
| x^0 y^3 | 3.603790E-04 | 0.00190033 | 9.884790E-04 | 5.818530E-04 | 1.993950E-04 |
| x^4 y^0 | 1.426930E-05 | -0.00107493 | -5.829080E-05 | -1.866150E-04 | -2.797250E-05 |
| x^2 y^2 | 1.678750E-05 | -5.039900E-04 | -4.423420E-05 | -1.495150E-04 | -2.753060E-05 |
| x^0 y^4 | 7.880640E-05 | -5.460340E-05 | -6.848460E-05 | -1.860400E-04 | -4.912130E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -18 | 0 | 0 | decenter first |
| 5 | 0 | -2.9305547 | 15 | 0 | 0 | decenter first |
| 7 | 0 | -4.9020534 | 13 | 0 | 0 | decenter first |
| 9 | 0 | -3.084671 | 8 | 0 | 0 | decenter first |
| 11 | 0 | -4.459294 | 5 | 0 | 0 | decenter first |
| 13 | 0 | -2.7351179 | -23 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | distance between the middle of the image and the ray through the middle of the stop | field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Curves of the lateral aberrations in figures of the patent.

## Notes

- The size of the picture is not printed for this embodiment. The traced one is 4.0 x 3.0 mm, as
  printed for the embodiments 4 and 5.
- Check: rays were traced through the stop to the image for all these fields. They meet within
  0.026 to 0.032 mm (rms diameter).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
