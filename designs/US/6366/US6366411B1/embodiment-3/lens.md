# Folded camera lens with 6 mirrors in one block, 4.67 mm, 40 x 52 degrees

- lens: US6366411B1/embodiment-3
- source: US6366411B1
- example: Embodiment 3, in text.md
- type: camera lens, folded
- elements: 1
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 4.67
- half_field_deg: 31.3
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block: a piece of glass or plastic with a curved face where the light goes
in, six curved mirrors that throw it to and fro inside, and a curved face where it goes out. The
mirrors are tilted and have no axis of symmetry, only a plane. By Canon, from the patent
"Reflecting type optical system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as Y, Z and an angle in the plane of the drawing, all
  from the middle of the stop. The angle turns counterclockwise, from z towards +y. The shifts,
  tilts and distances here were calculated from these numbers.
- Off-axis conic: z = A / B, with A = (a+b) (y² cos² t + x²) and B = 2 a b cos t [1 + (b-a) y sin
  t / (2ab) + sqrt(1 + (b-a) y sin t / (ab) - y²/(ab) - (4ab cos² t + (a+b)² sin² t) x² / (4 a² b²
  cos² t))]. It is a piece of a conic with its two foci at the distances a and b from the vertex,
  seen from a point beside the axis. The sum of the coefficients times x^m y^n is added. The
  numbers a, b and t stand in the table of the coefficients.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.5.
- Fields, field angle in deg as (x, y): (0, 0), (0, 20), (0, -20), (26, 0), (26, 20), (26, -20).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.25 | air | stop, surface 1 in the patent |
| 2 | sphere | 9.799 | 6.75 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | off-axis conic | infinity | -7.9173874 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | off-axis conic | infinity | 7.3438532 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | off-axis conic | infinity | -7.501166 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | off-axis conic | infinity | 6.0764113 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | off-axis conic | infinity | -8.0201488 | mirror | mirror inside the prism, surface 7 in the patent |
| 13 | coordinate break |  | 0 |  |  |
| 14 | off-axis conic | infinity | 3.808638 | mirror | mirror inside the prism, surface 8 in the patent |
| 15 | coordinate break |  | 0 |  |  |
| 16 | sphere | -17.732 | 1.0000497 | air | surface 9 in the patent |
| 17 | coordinate break |  | 0 |  |  |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 | surface 12 | surface 14 |
|---|---|---|---|---|---|---|
| a | -100 | -13.6388 | -12.7617 | -9.22255 | -14.4157 | 688.885 |
| b | -8.74864 | -77.5615 | -23.9346 | -46.8183 | -25.2331 | 12652.7 |
| t (deg) | 18.8037 | 52.1719 | 44.1911 | 65.5811 | 33.603 | -86.9057 |
| x^2 y^1 | -0.00107411 | -0.00333476 | -1.600470E-04 | -3.514300E-06 | 1.492520E-06 | -1.969130E-05 |
| x^0 y^3 | -6.483910E-04 | 2.958620E-05 | 1.055430E-04 | -2.853390E-07 | 4.538390E-07 | -6.585800E-06 |
| x^4 y^0 | 3.643510E-05 | 3.724730E-04 | -4.865540E-06 | 2.735650E-06 | 1.779010E-07 | -1.210010E-05 |
| x^2 y^2 | 2.689770E-04 | -2.715210E-04 | -4.742440E-05 | -3.642520E-06 | -3.375630E-07 | 6.010160E-06 |
| x^0 y^4 | 7.881980E-05 | 5.140200E-04 | 5.778040E-06 | -8.245080E-07 | 1.600600E-07 | -1.390360E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -25.18 | 0 | 0 | decenter first |
| 5 | 0 | -3.7254498 | 7.7 | 0 | 0 | decenter first |
| 7 | 0 | -4.74501 | 1.94 | 0 | 0 | decenter first |
| 9 | 0 | -4.5050427 | 15.05 | 0 | 0 | decenter first |
| 11 | 0 | -6.2921956 | 19.05 | 0 | 0 | decenter first |
| 13 | 0 | -4.0747163 | 21.99 | 0 | 0 | decenter first |
| 15 | 0 | -4.3745602 | 48.92 | 0 | 0 | decenter first |
| 17 | 0 | 0.0007495 | 0 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y | image height in y, mean of the two sides | (0, 20) and (0, -20) | 1.5 | mm | 0.075 | printed | data of the embodiment, image size |
| height_x | image height in x | (26, 0) | 2.0 | mm | 0.17 | printed | data of the embodiment, image size |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.036 to
  0.114 mm (rms diameter).
- Focal length: the patent prints none for it. 4.67 mm was traced with a ray close to the middle
  ray (in y it is 4.16 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
