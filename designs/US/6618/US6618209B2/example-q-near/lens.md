# Camera lens with a mirror that changes shape between two fixed mirrors, near object, example Q

- lens: US6618209B2/example-q-near
- source: US6618209B2
- example: example Q, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere, freeform XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 4.9
- f_number: 2.85
- half_field_deg: 33.2
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens by Olympus. Three mirrors stand between the front and the rear lens group. The
middle one is the stop and changes its shape: it is flat for far objects and curved for near ones,
so no lens has to move. The two fixed mirrors bring the light back to its old direction. This file
has the lens with the mirror for an object at 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface. At each mirror
  one coordinate break tilts the axes to the mirror, and the next one turns them on by the same
  angle and points z along the light again, so the light always runs towards +z between the
  mirrors.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the distance from surface to surface along the middle ray and the tilt of each
  mirror against this ray. The shifts and tilts here were calculated from these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are taken as those of the d line (587.56 nm). The patent does not name the
  line.

## System

- Object at a distance of 100 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter 1.72.
- Fields, field angle in deg as (x, y): (0, 0), (0, 21.4), (0, -21.4), (27.59, 0), (27.59, 21.4),
  (27.59, -21.4).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 36.5899 | 1 | 1.48749 / 70.23 | surface 1 in the patent |
| 2 | sphere | 12.1684 | 2.7677 | air | surface 2 in the patent |
| 3 | sphere | -341.4943 | 1 | 1.48749 / 70.23 | surface 3 in the patent |
| 4 | sphere | 18.2089 | 11 | air | surface 4 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | sphere | infinity | -5.3891 | mirror | fixed mirror, surface 5 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -9.334195 | mirror | stop, mirror that changes its shape, surface 6 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | sphere | infinity | -6 | mirror | fixed mirror, surface 7 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | 41.9025 | 2.6878 | 1.72916 / 54.68 | surface 8 in the patent |
| 13 | even asphere | -24.4119 | 1.0662 | air | surface 9 in the patent |
| 14 | sphere | 10.1322 | 8.067 | 1.61272 / 58.72 | surface 10 in the patent |
| 15 | sphere | -11.8044 | 0.8 | 1.80518 / 25.42 | surface 11 in the patent |
| 16 | sphere | 8.4876 | 3.5437 | air | surface 12 in the patent |
| 17 | sphere | -41.3432 | 2.2642 | 1.6516 / 58.55 | surface 13 in the patent |
| 18 | even asphere | -7.7623 | 0.1 | air | surface 14 in the patent |
| 19 | sphere | infinity | 1.5 | 1.51633 / 64.14 | surface 15 in the patent |
| 20 | sphere | infinity | 2 | 1.54771 / 62.84 | surface 16 in the patent |
| 21 | sphere | infinity | 1 | air | surface 17 in the patent |
| 22 | sphere | infinity | 1.4 | 1.51633 / 64.14 | surface 18 in the patent |
| 23 | sphere | infinity | 1.1889 | air | surface 19 in the patent |
| 24 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 2.204400E-05 | 5.682200E-09 | -2.919100E-09 | 0 |
| 18 | 0 | 8.755800E-04 | -3.446400E-05 | 2.063700E-06 | -4.686400E-08 |

| term | surface 8 |
|---|---|
| K | 0 |
| x^2 y^0 | -4.758700E-04 |
| x^0 y^2 | -3.562800E-04 |
| x^2 y^1 | 1.301300E-05 |
| x^4 y^0 | 3.363100E-06 |
| x^2 y^2 | 8.767100E-06 |
| x^2 y^3 | -1.486500E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 60 | 0 | 0 | decenter first |
| 7 | 0 | 9.334195 | -150 | 0 | 0 | decenter first |
| 9 | 0 | -5.3891 | -150 | 0 | 0 | decenter first |
| 11 | 0 | 10.3923048 | -120 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.02 | printed | image plane of the table of example Q in text.md |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The spots are 1 um rms in the middle, up to 10 um at the middle of the sides of the picture and
  up to 108 um in its corners, for the full pupil. The rays close to the axis meet -0.000 mm from
  the image plane.
- Calculated focal length 4.991 mm in x and 4.991 mm in y, printed 4.9 mm.
- Entrance pupil diameter: focal length divided by F-number.
- The text prints the full angle of the corner. The half angles in x and y are split from it for a
  picture of 4 by 3, with the short side in the plane of the drawing as the text says.
- The stop is on the tilted mirror. The spots in the corners are calculated with two thirds of the
  pupil, because a round beam does not fit through a round stop on this mirror.
- The text gives a focal length of 4.49 mm, F/2.78 and 69.7 degrees for example Q and 4.90 mm,
  F/2.85 and 66.3 degrees for example P. The tables show that the two sets are exchanged. The
  right ones stand here.
- The table counts the two spaces between the mirrors along the straight axis, 5.3891 each. Along
  the light they are 5.3891 / cos 60° = 10.7782. The variable mirror then stands 9.33 mm beside
  the axis, and the text prints 9.333.
- The table marks the two fixed mirrors, surfaces 5 and 7, only as reference planes. The text says
  that they are flat mirrors.
- The mirror changes its shape. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-q, example-q-near. They are the same lens.
- The coefficients C4, C6, C8, C10, C11, C13, C15, C17, C19, C21 belong to x², y², x² y, y³, x⁴,
  x² y², y⁴, x⁴ y, x² y³, y⁵.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
