# Folded camera lens with freeform prisms, 3.69 mm, F/2.8

- lens: US6166858A/example-2
- source: US6166858A
- example: Example 2, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.69
- f_number: 2.8
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. Two prisms stand one behind the other with
the stop between them. By Olympus, from the patent "Image-forming optical system using prism
elements".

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
- Stop: surface 12.
- Entrance pupil diameter 1.15.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.3), (0, -20.3), (26.3, 0), (26.3, 20.3),
  (26.3, -20.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 22, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 7.3236223 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -9.3540608 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 1.6060089 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | even asphere | -63.89 | 0 | air | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity | 1 | air | surface 6 in the patent |
| 12 | sphere | infinity | 1.68 | air | stop, surface 7 in the patent |
| 13 | sphere | infinity | 0 | air | surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | even asphere | -12.04 | 3.6840755 | 1.4924 / 57.6 | surface 9 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | XY polynomial | infinity | -2.4836077 | mirror | mirror inside the prism, surface 10 in the patent |
| 18 | coordinate break |  | 0 |  |  |
| 19 | XY polynomial | infinity | 0 | air | surface 11 in the patent |
| 20 | coordinate break |  | 0 |  |  |
| 21 | sphere | infinity | -2.76 | air | surface 12 in the patent |
| 22 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 9 | 0 | 6.972000E-04 |
| 15 | 0 | 6.604500E-04 |

| term | surface 3 | surface 5 | surface 7 | surface 17 | surface 19 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.02099 | 0.023988 | 0.021843 | -0.037437 | 0.010459 |
| x^0 y^2 | 0.027417 | 0.018664 | 0.010184 | -0.03029 | -0.010723 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 4.18 | 0 | 0 | decenter first |
| 4 | 0 | 0.354763 | 25.43 | 0 | 0 | decenter first |
| 6 | 0 | 5.0243554 | -13.51 | 0 | 0 | decenter first |
| 8 | 0 | 1.431515 | -43.42 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 2.51 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 13.81 | 0 | 0 | decenter first |
| 16 | 0 | 0.5966472 | -36.92 | 0 | 0 | decenter first |
| 18 | 0 | -1.3103407 | -47.8 | 0 | 0 | decenter first |
| 20 | 0 | 0 | 30.83 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.3, 0) | 1.6 | mm | 0.12 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.3) | 1.2 | mm | 0.096 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints the distance behind the surface of surface 12 as 2.76. With it the picture is
  not sharp. With -2.76 it is, and so this is used.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.002 to
  0.013 mm (rms diameter).
- Focal length: the text prints 3.24 mm once for all examples, which belongs to F/2.8 and the pupil.
  For this example 3.69 mm was traced with a ray close to the axial ray (in y it is 3.66 mm).
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
