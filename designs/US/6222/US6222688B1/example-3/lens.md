# Folded camera lens with freeform prism, 5 mm, F/4.3

- lens: US6222688B1/example-3
- source: US6222688B1
- example: Example 3, in text.md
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
- Stop: surface 1.
- Entrance pupil diameter 1.156.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20.34), (0, -20.34), (26.31, 0), (26.31,
  20.34), (26.31, -20.34), (-26.31, 0), (-26.31, 20.34), (-26.31, -20.34).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air | stop, surface 1 in the patent |
| 2 | XY polynomial | infinity | 4 | 1.5254 / 55.8 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | XY polynomial | infinity | -6.1526369 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | XY polynomial | infinity | 5.3911902 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | XY polynomial | infinity | -6.6026084 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | XY polynomial | infinity | 4.4404551 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | XY polynomial | infinity | 0 | air | surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | sphere | infinity | 1 | air | surface 8 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 2 | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 |
|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^0 | -0.018375 | -0.022293 | 0.03412 | -0.050907 | 0.033646 | 0.13158 |
| x^1 y^1 |  | 0.021924 | -0.022426 | -0.011834 | 0.055435 |  |
| x^0 y^2 | 0.14033 | -0.039952 | 0.014133 | -0.041592 | 0.024099 | -0.053652 |
| x^3 y^0 |  | 0.0021019 | 0.0024639 | 0.0014998 | 0.0017713 |  |
| x^2 y^1 |  | 0.0029617 | 0.0025496 | 8.659500E-04 | -0.004653 |  |
| x^1 y^2 |  | -6.234100E-04 | -8.708200E-04 | 7.533800E-04 | 0.0019167 |  |
| x^0 y^3 |  | 0.0022199 | 6.097700E-04 | 1.236400E-05 | -0.0025902 |  |
| x^4 y^0 |  | -3.331800E-05 | -1.940100E-04 | 1.548300E-04 | -2.064500E-05 |  |
| x^3 y^1 |  | 2.409800E-04 | -3.087500E-04 | 1.478300E-05 | -3.644900E-04 |  |
| x^2 y^2 |  | 0.0010247 | 0.0011466 | -1.997300E-04 | 4.885900E-04 |  |
| x^1 y^3 |  | 4.781800E-04 | -3.711000E-04 | -6.922500E-06 | 9.642300E-04 |  |
| x^0 y^4 |  | 0.0020648 | 7.888900E-05 | -7.361200E-05 | 4.906300E-05 |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -20.1 | -18.97 | 0 | decenter first |
| 5 | 2.1148008 | -2.3817382 | -3.3005366 | -23.4383777 | 1.4515767 | decenter first |
| 7 | -0.4964652 | -1.6396921 | 34.0820953 | -9.6325739 | -30.7411034 | decenter first |
| 9 | -0.608549 | 2.0087883 | -4.2217729 | 23.2982135 | 3.0071733 | decenter first |
| 11 | 1.5263711 | 1.7182985 | -21.1546682 | 17.7746625 | 6.7371441 | decenter first |
| 13 | 0 | 0 | 0 | 0 | 11.05 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_x | image height in x | (26.31, 0) | 2.451 | mm | 0.12 | printed | text, description of the examples |
| height_y | image height in y, sign left out | (0, 20.34) | 1.838 | mm | 0.15 | printed | text, description of the examples |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.013 to
  0.105 mm (rms diameter).
- Focal length: the patent prints 5 mm. It is the picture height divided by the tangent of the field
  angle, which the rows height_x and height_y test. Traced with rays close to the axial ray it is
  5.91 mm in x and 4.88 mm in y.
- A face that is used more than once has a row for each pass.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
