# Folded camera lens with freeform prisms, 3.2 mm, F/2.8

- lens: US6147808A/example-2
- source: US6147808A
- example: Example 2, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.2
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. Two prisms stand one behind the other with
the stop between them. By Olympus, from the patent "Decentered image-forming optical system".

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
- Stop: surface 12.
- Entrance pupil diameter 1.15.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.3), (0, -20.3), (26.3, 0), (26.3, 20.3),
  (26.3, -20.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0.42 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 5.2232093 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -8.042907 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 3.2627606 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 0 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 9.65 | air | surface 6 in the patent |
| 12 | sphere | infinity | 2.07 | air | stop, surface 7 in the patent |
| 13 | sphere | infinity | 0 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | XY polynomial | infinity | 3.7655562 | 1.4924 / 57.6 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -3.0218768 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 0 | air | surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | -1.86 | air | surface 12 in the patent |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 | surface 15 | surface 17 | surface 19 |
|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.011955 | 0.015256 | 0.011955 | -0.005828 | 0.027995 | -0.037858 | -0.0021744 |
| x^0 y^2 | 0.001552 | 0.0069408 | 0.001552 | -0.02022 | 0.0070096 | -0.034001 | -0.024022 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 7.85 | 3.79 | 0 | 0 | decenter first |
| 4 | 0 | -7.5913493 | 26.26 | 0 | 0 | decenter first |
| 6 | 0 | 4.4969042 | -26.26 | 0 | 0 | decenter first |
| 8 | 0 | 4.7560691 | -51.06 | 0 | 0 | decenter first |
| 10 | 0 | 0 | -6.67 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 19.57 | 0 | 0 | decenter first |
| 16 | 0 | 0.8716572 | -34.72 | 0 | 0 | decenter first |
| 18 | 0 | -1.212378 | -40.75 | 0 | 0 | decenter first |
| 20 | 0 | 0 | 29.07 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.3, 0) | 1.6 | mm | 0.16 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.3) | 1.2 | mm | 0.13 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints the distance behind the surface of surface 12 as 1.86. With it the picture is
  not sharp. With -1.86 it is, and so this is used.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.032 to
  0.050 mm (rms diameter).
- Focal length: the text prints 3.24 mm once for all examples, which belongs to F/2.8 and the pupil.
  For this example 3.2 mm was traced with a ray close to the axial ray (in y it is 3.21 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
