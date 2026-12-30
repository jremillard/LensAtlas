# Folded camera lens with freeform prism, 3.82 mm, F/2.8

- lens: US6510006B1/example-3
- source: US6510006B1
- example: Example 3, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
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
- Stop: surface 9.
- Entrance pupil diameter 1.168.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.3), (0, -20.3), (26.3, 0), (26.3, 20.3),
  (26.3, -20.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 4.6049281 | 1.4924 / 57.6 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | -6.8405593 | mirror | mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | 2.6960461 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | sphere | infinity | 6.18 | 1.4924 / 57.6 | stop, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | -2.6856513 | mirror | mirror inside the prism, surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | XY polynomial | infinity | 4.6624359 | mirror | mirror inside the prism, surface 7 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -34.67 | 0.1017004 | air | surface 8 in the patent |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 2.32 | air | surface 9 in the patent |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 11 | surface 13 |
|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.051017 | 0.044288 | 0.019287 | -0.010634 | 0.021589 |
| x^0 y^2 | 0.027482 | 0.0058438 | -0.0090886 | -0.018892 | 0.012903 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 10.17 | 0 | 0 | decenter first |
| 4 | 0 | 0.5517585 | 30.21 | 0 | 0 | decenter first |
| 6 | 0 | 5.1568642 | -14.26 | 0 | 0 | decenter first |
| 8 | 0 | 3.3600945 | -51.27 | 0 | 0 | decenter first |
| 10 | 0 | 0 | 26.28 | 0 | 0 | decenter first |
| 12 | 0 | 1.3281857 | 53.95 | 0 | 0 | decenter first |
| 14 | 0 | -2.4466695 | 38.19 | 0 | 0 | decenter first |
| 16 | 0 | -0.3770372 | -15.81 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.58 | printed | place of the image in the table |
| height_x | image height in x | (26.3, 0) | 1.6 | mm | 0.15 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.3) | 1.2 | mm | 0.46 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The ray straight ahead through the middle of the stop meets the image 0.39 mm beside the middle
  of the image plane as the patent places it. The picture is sharp, so one of the printed tilts or
  shifts may be off by a digit; it could not be found which one.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.003 to
  0.017 mm (rms diameter).
- Focal length: the text prints about 3.27 mm once for all examples. For this example 3.82 mm was
  traced with a ray close to the axial ray (in y it is 3.93 mm).
- A face that is used more than once has a row for each pass.
- Entrance pupil: the patent prints only F/2.8 and a focal length of about 3.27 mm for all
  examples. The diameter is the second divided by the first.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
