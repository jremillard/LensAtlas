# Folded camera lens with freeform prism, 5 mm, F/4.3

- lens: US6222688B1/example-1
- source: US6222688B1
- example: Example 1, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 4.3
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in which plastic prisms with free curved faces fold the light. Some faces of the
prisms are used as mirrors, and all of them help to form the picture. No face has an axis of
symmetry, so the tilted faces do not spoil the picture. One prism does all the work. By Olympus,
from the patent "Decentered optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x, and about z it turns the
  x axis towards +y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter 1.156.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.34), (0, -20.34), (26.31, 0), (26.31,
  20.34), (26.31, -20.34), (-26.31, 0), (-26.31, 20.34), (-26.31, -20.34).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | XY polynomial | infinity | 2 | 1.5254 / 55.8 | surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | -3.5355339 | mirror | mirror inside the prism, surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | XY polynomial | infinity | 3.5355339 | mirror | stop, mirror inside the prism, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -3.5355339 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | XY polynomial | infinity | 2.8284271 | mirror | mirror inside the prism, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 0 | air | surface 6 in the patent |
| 12 | sphere | infinity | 1 | air | surface 7 in the patent |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 1 | surface 3 | surface 5 | surface 7 | surface 9 | surface 11 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | 0.0031749 | 0.0051464 | -6.043400E-04 | -0.019748 | -0.0061278 | -0.10867 |
| x^1 y^1 |  | -0.0015386 | 3.948500E-04 | 0.0060908 | 0.0090012 |  |
| x^0 y^2 | 0.020171 | 0.0047117 | 0.0062732 | -0.01362 | 0.022363 | 0.119 |
| x^3 y^0 |  | -0.0014403 | -0.0015605 | -6.437700E-04 | 2.242100E-04 |  |
| x^2 y^1 |  | 4.195000E-04 | 8.161300E-04 | 2.761200E-04 | -5.173800E-04 |  |
| x^1 y^2 |  | -4.996600E-04 | -0.0017475 | -0.0016499 | 0.0010763 |  |
| x^0 y^3 |  | -5.173500E-04 | -0.0019456 | 0.0015901 | 3.154500E-04 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -3.5355339 | -45 | 45 | 0 | decenter first |
| 6 | 3.5355339 | 0 | -180 | 90 | -180 | decenter first |
| 8 | -3.5355339 | 0 | 54.7356103 | 30 | 144.7356103 | decenter first |
| 10 | 0 | 2.8284271 | -45 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.31, 0) | 2.451 | mm | 0.12 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.34) | 1.838 | mm | 0.15 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.018 to
  0.079 mm (rms diameter).
- Focal length: the patent prints 5 mm. It is the picture height divided by the tangent of the field
  angle, which the rows height_x and height_y test. Traced with rays close to the axial ray it is
  5.71 mm in x and 5.15 mm in y.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
