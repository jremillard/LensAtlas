# Folded camera lens with freeform prism, 3.27 mm, F/2.8

- lens: US6788343B1/example-14
- source: US6788343B1
- example: Example 14, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.27
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. One prism does all the work, and the light
goes round in it. By Olympus, from the patent "Image-forming optical system".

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
- Entrance pupil diameter 1.168.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.3), (0, -20.3), (26.3, 0), (26.3, 20.3),
  (26.3, -20.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 20, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | -0.37 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 2.9980071 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -4.42687 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 4.7234057 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -1.770511 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -4.39 | 1.4924 / 57.6 | stop, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 4.9086447 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -3.4918743 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 0 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | -2.33 | air | surface 10 in the patent |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.040827 | 0.027721 | 0.040827 | 0.11023 | 0.034559 | -0.021578 | 0.003929 |
| x^0 y^2 | 0.0059635 | 0.014635 | 0.0059635 | 0.0094811 | 0.015109 | -0.02994 | -0.14942 |
| x^2 y^1 | 1.146100E-04 | 2.478100E-04 | 1.146100E-04 | 0.0032039 | 0.0019022 | 8.748400E-04 | -0.0092481 |
| x^0 y^3 | -2.150700E-04 | -2.281300E-04 | -2.150700E-04 | -1.586500E-04 | 7.286400E-04 | -1.710000E-04 | -0.0046761 |
| x^4 y^0 | 5.120800E-05 | -2.592800E-05 | 5.120800E-05 | 0.0028756 | -2.814300E-05 | 1.961100E-06 | -0.0015588 |
| x^2 y^2 | -3.201000E-05 | -7.577400E-05 | -3.201000E-05 | 5.891000E-04 | 2.426500E-05 | -4.729700E-05 | -0.0033748 |
| x^0 y^4 | -6.723300E-06 | -2.034500E-05 | -6.723300E-06 | 3.149400E-05 | -3.047300E-05 | -8.078300E-05 | -0.012423 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.76 | -4.15 | 0 | 0 | decenter first |
| 4 | 0 | -3.8670988 | 27 | 0 | 0 | decenter first |
| 6 | 0 | 2.0845435 | -27 | 0 | 0 | decenter first |
| 8 | 0 | 6.0941561 | -0.96 | 0 | 0 | decenter first |
| 10 | 0 | 2.2064656 | 51.28 | 0 | 0 | decenter first |
| 12 | 0 | 0 | -24.21 | 0 | 0 | decenter first |
| 14 | 0 | 2.2115622 | 0.36 | 0 | 0 | decenter first |
| 16 | 0 | 1.5984098 | 31.3 | 0 | 0 | decenter first |
| 18 | 0 | 0 | -10.09 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.3, 0) | 1.6 | mm | 0.08 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.3) | 1.2 | mm | 0.096 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.002 to
  0.015 mm (rms diameter).
- Focal length: the text prints about 3.27 mm once for all examples. For this example 3.27 mm was
  traced with a ray close to the axial ray (in y it is 3.27 mm).
- A face that is used more than once has a row for each pass.
- Entrance pupil: the patent prints only F/2.8 and a focal length of about 3.27 mm for all
  examples. The diameter is the second divided by the first.
- The patent gives the size of the picture as 3.2 mm x 2.4 mm for all examples.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
