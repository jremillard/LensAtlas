# Folded camera lens with freeform prisms, 3.77 mm, F/2.8

- lens: US7110191B2/example-1
- source: US7110191B2
- example: Example 1, in text.md
- type: camera lens, folded
- elements: 4
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.77
- f_number: 2.8
- half_field_deg: 31.4
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. Two prisms stand one behind the other with
the stop between them, behind a flat cover plate. By Olympus, from the patent "Imaging optical
system".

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
- Stop: surface 10.
- Entrance pupil diameter 1.3.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.15), (0, -20.15), (26.06, 0), (26.06,
  20.15), (26.06, -20.15).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.5 | 1.495 / 65 | surface 1 in the patent |
| 2 | sphere | infinity | 0.14 | air | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | 2.6999605 | 1.6069 / 27 | surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | -2.0033248 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -0.5830903 | air | surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | -0.1811066 | air | stop, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | -4.5308737 | 1.5256 / 56.4 | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | XY polynomial | infinity | 2.6727592 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | XY polynomial | infinity | -2.9605752 | mirror | mirror inside the prism, surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | XY polynomial | infinity | -0.31 | air | surface 10 in the patent |
| 19 | coordinate break |  | 0 |  |  |
| 20 | sphere | infinity | 0.3 | 1.5163 / 64.1 | surface 11 in the patent |
| 21 | sphere | infinity | 0.63 | air | surface 12 in the patent |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 12 | surface 14 | surface 16 | surface 18 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^0 y^1 |  |  | -0.033425 | -0.028391 |  |  | 0.04864 |
| x^2 y^0 | 0.041709 | -0.0039587 | -0.078403 | 0.12123 | 0.03855 | -0.024098 | 0.037051 |
| x^0 y^2 | 0.065908 | 0.027654 | -0.040695 | -0.083113 | 0.041924 | 0.011095 | 0.063083 |
| x^2 y^1 | -1.068800E-04 | -0.0010723 | -0.0088984 | 0.0078309 | 0.0017538 | 2.524300E-04 | 0.0014429 |
| x^0 y^3 | -0.0011246 | 0.0019555 | 0.0062496 | 0.002191 | -3.904500E-04 | 8.068300E-05 | 2.161000E-04 |
| x^4 y^0 | 6.659900E-04 | 7.751600E-05 | -0.001572 | 0.0065905 | 8.747500E-05 | -1.008600E-04 | -0.0084235 |
| x^2 y^2 | 0.0016298 | -1.702900E-04 | -0.027166 | -0.017892 | 6.477800E-04 | 8.376300E-04 | -0.0088574 |
| x^0 y^4 | 7.470800E-04 | 3.400700E-04 | 0.0014357 | 0.0015127 | 1.738600E-04 | 3.591900E-04 | -0.0046112 |
| x^4 y^1 | -2.950700E-05 | -3.468000E-05 | -6.551500E-04 | -6.754700E-04 | -1.037600E-05 | -6.651500E-05 | -4.486100E-04 |
| x^2 y^3 | 9.716900E-05 | 1.047600E-04 | 3.691100E-04 | 4.322400E-04 | -1.620200E-06 | 5.214900E-05 | 5.308100E-04 |
| x^0 y^5 | -1.756600E-04 | 4.818000E-06 | -2.192800E-04 | -8.346300E-05 | -1.731400E-05 | 6.621200E-05 | 0.0011103 |
| x^6 y^0 | -2.584000E-06 | -6.280100E-06 | 0.0018341 | -2.399100E-04 | -2.335100E-07 | 4.104000E-07 | 4.352900E-04 |
| x^4 y^2 | 5.731500E-05 | -4.757100E-07 | -0.0030393 | -0.0081334 | 1.125700E-05 | 4.089500E-06 | 5.087900E-04 |
| x^2 y^4 | -3.427100E-05 | 1.608200E-05 | 0.0020951 | 7.914400E-04 | -9.677300E-06 | -6.484200E-06 | 0.001088 |
| x^0 y^6 | 3.086000E-05 | -8.111800E-06 | -6.764900E-04 | -4.966200E-04 | -9.851800E-06 | -9.815200E-06 | -1.246700E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0.95 | 0 | 0 | decenter first |
| 5 | 0 | 0.0247684 | 40.8 | 0 | 0 | decenter first |
| 7 | 0 | 1.7639699 | 42.11 | 0 | 0 | decenter first |
| 9 | 0 | 0.00238 | 0 | 0 | 0 | decenter first |
| 11 | 0 | -0.0006328 | 0 | 0 | 0 | decenter first |
| 13 | 0 | -0.0456477 | 17.43 | 0 | 0 | decenter first |
| 15 | 0 | -0.8736467 | 48.8 | 0 | 0 | decenter first |
| 17 | 0 | 1.7723133 | 29.91 | 0 | 0 | decenter first |
| 19 | 0 | 0 | -180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.06, 0) | 1.8 | mm | 0.09 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.15) | 1.35 | mm | 0.11 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.001 to
  0.002 mm (rms diameter).
- Focal length: the patent prints none for this example. 3.77 mm was traced with a ray close to
  the axial ray (in y it is 3.79 mm).
- A face that is used more than once has a row for each pass.
- The patent prints 20.06 degrees for the half angle in x and a focal length of 2.68 mm. Both do
  not fit the image of 3.6 mm x 2.7 mm, the pupil of 1.3 mm and F/2.8. With 26.06 degrees the edge
  of the picture falls on the printed place, and 1.3 mm x 2.8 is 3.64 mm, near the traced value.
  So 26.06 degrees is used.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
