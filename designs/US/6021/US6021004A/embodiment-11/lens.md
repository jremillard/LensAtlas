# Folded zoom lens from two pairs of curved mirrors in air, 5.8 to 8.7 mm

- lens: US6021004A/embodiment-11
- source: US6021004A
- example: embodiment 11
- type: zoom lens
- elements: 4
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- focal_length_mm: 5.9
- half_field_deg: 23.4
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens by Canon for a small video camera, from the patent "Reflecting type of zoom lens". It
has no glass at all: four curved mirrors do the work, two on each of two carriers. All curved
mirrors are tilted and have no axis of symmetry. The carriers slide along one straight line to
change the focal length 1.5 times. The stop is in front, and the light forms a first image inside
the lens.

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
  from surface 1. The angle turns counterclockwise, from z towards +y. The shifts, tilts and
  distances here were calculated from these numbers. As in the patent, the axis of each surface is
  turned so that it points along the light after an even number of mirrors and against it after an
  odd number.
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
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

| position | d7 | d13 | entrance pupil diameter | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|---|
| 1 | -35.17 | -13 | 1.5 | 23.4 | 14.5 | 19.1 |
| 2 | -30.34 | -14.69 | 1.9 | 19.1 | 11.7 | 15.5 |
| 3 | -27.18 | -16.39 | 2.2 | 16.1 | 9.8 | 13.0 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 8.74 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | off-axis conic | infinity | -8.4852814 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | off-axis conic | infinity | 0 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | d7 | air | helper plane for the zoom step, not in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | off-axis conic | infinity | -9.0644109 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | off-axis conic | infinity | 0 | mirror | surface 5 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | d13 | air | helper plane for the zoom step, not in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 9 | surface 11 |
|---|---|---|---|---|
| a | 24.7149 | 58.7463 | -39.7374 | 24.2672 |
| b | -9.14502 | 18.6088 | -28.6784 | -108.103 |
| t (deg) | 0.921754 | 61.5169 | 21.3848 | 50.8828 |
| x^2 y^1 | 0.00192296 | -2.025430E-04 | -3.535580E-05 | -2.615560E-04 |
| x^0 y^3 | -5.132000E-04 | -2.898080E-05 | -1.275240E-05 | 4.415900E-04 |
| x^4 y^0 | 3.066360E-04 | -1.858750E-04 | 3.203790E-06 | 5.762300E-05 |
| x^2 y^2 | 1.760490E-04 | 6.172320E-05 | -3.567950E-05 | -3.794710E-05 |
| x^0 y^4 | -4.030690E-05 | -4.328830E-05 | -1.293140E-06 | 2.977240E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -8.4852814 | -90 | 0 | 0 | decenter first |
| 6 | 0 | 0 | 135 | 0 | 0 | decenter first |
| 8 | 0 | 0 | -155.0054789 | 0 | 0 | decenter first |
| 10 | 0 | 4.225749 | 0 | 0 | 0 | decenter first |
| 12 | 0 | 0 | 155.0054789 | 0 | 0 | decenter first |
| 14 | 0 | 0 | 180 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center1 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 1, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y1 | image height in y, mean of the two sides | position 1, fields (0, 19.1) and (0, -19.1) | 2.0 | mm | 0.1 | printed | image size and angle of view |
| height_x1 | image height in x | position 1, field (14.5, 0) | 1.5 | mm | 0.075 | printed | image size and angle of view |
| center2 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 2, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y2 | image height in y, mean of the two sides | position 2, fields (0, 15.5) and (0, -15.5) | 2.0 | mm | 0.1 | printed | image size and angle of view |
| height_x2 | image height in x | position 2, field (11.7, 0) | 1.5 | mm | 0.075 | printed | image size and angle of view |
| center3 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 3, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y3 | image height in y, mean of the two sides | position 3, fields (0, 13) and (0, -13) | 2.0 | mm | 0.1 | printed | image size and angle of view |
| height_x3 | image height in x | position 3, field (9.8, 0) | 1.5 | mm | 0.075 | printed | image size and angle of view |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The patent prints the angles of surface 3 (45 degrees), surface 4 (25 degrees), surface 5 (25
  degrees) without their sign. The right angle follows from the printed places of the surfaces and
  the law of reflection: -45, -25, -25 degrees (surfaces 4 and 5: -24.9945, from the rounded
  places).
- The patent prints D1 = 2.74, copied from embodiment 5. The printed places of surfaces 1 and 2
  give 8.74, which is used here.
- Check: rays with the printed stop size were traced for all fields and positions. They meet
  within 0.046 to 0.120 mm (rms diameter).
- Focal length: the patent prints none. Traced with rays close to the middle ray it is 5.90 mm in
  x and 6.14 mm in y at the wide end, 8.90 and 8.86 mm at the long end.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
