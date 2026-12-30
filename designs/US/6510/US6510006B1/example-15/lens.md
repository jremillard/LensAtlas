# Folded camera lens with freeform prism, 3.27 mm, F/2.8

- lens: US6510006B1/example-15
- source: US6510006B1
- example: Example 15, in text.md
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
| 1 | sphere | infinity | 1.51 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 3.5586681 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -4.7635597 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 2.5786075 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | -1.268954 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | -8.72 | 1.4924 / 57.6 | stop, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 3.0783565 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | -4.5613209 | mirror | mirror inside the prism, surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | 0 | air | surface 9 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | sphere | infinity | -2 | air | surface 10 in the patent |
| 20 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 13 | surface 15 | surface 17 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.048535 | 0.041383 | 0.048535 | 0.049345 | 0.018813 | -0.027646 | -0.055178 |
| x^0 y^2 | 0.013761 | 0.023986 | 0.013761 | 0.012343 | 0.0096126 | -0.028089 | -0.19134 |
| x^2 y^1 | 2.793000E-04 | -3.915500E-05 | 2.793000E-04 | -1.415600E-04 | -0.0011595 | -7.805600E-04 | -0.017197 |
| x^0 y^3 | -3.512400E-04 | -3.160600E-04 | -3.512400E-04 | -6.801000E-04 | -0.0010682 | -1.925100E-04 | -0.010841 |
| x^4 y^0 | 1.080900E-04 | -1.016600E-04 | 1.080900E-04 | 9.377300E-04 | -7.570700E-06 | -3.252800E-06 |  |
| x^2 y^2 | -7.472000E-05 | -2.788300E-04 | -7.472000E-05 | 1.360500E-04 | -3.749700E-05 | 2.813500E-05 | -9.184900E-04 |
| x^0 y^4 | -6.292100E-05 | -1.777400E-04 | -6.292100E-05 | -5.747400E-05 | 3.314500E-05 | 7.178300E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 5.23 | 20.43 | 0 | 0 | decenter first |
| 4 | 0 | -4.511583 | 17.73 | 0 | 0 | decenter first |
| 6 | 0 | 3.2135648 | -17.73 | 0 | 0 | decenter first |
| 8 | 0 | 3.276169 | -8.11 | 0 | 0 | decenter first |
| 10 | 0 | 1.2172739 | 43.64 | 0 | 0 | decenter first |
| 12 | 0 | 0 | -26.11 | 0 | 0 | decenter first |
| 14 | 0 | 1.5092452 | -51.57 | 0 | 0 | decenter first |
| 16 | 0 | -2.1733042 | -39.09 | 0 | 0 | decenter first |
| 18 | 0 | 0 | 20.6 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.3, 0) | 1.6 | mm | 0.08 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.3) | 1.2 | mm | 0.096 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.004 to
  0.018 mm (rms diameter).
- Focal length: the text prints about 3.27 mm once for all examples. For this example 3.27 mm was
  traced with a ray close to the axial ray (in y it is 3.28 mm).
- A face that is used more than once has a row for each pass.
- Entrance pupil: the patent prints only F/2.8 and a focal length of about 3.27 mm for all
  examples. The diameter is the second divided by the first.
- The patent gives the size of the picture as 3.2 mm x 2.4 mm for all examples.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
