# Folded zoom lens from two pairs of curved mirrors in air, 5.8 to 8.7 mm

- lens: US6021004A/embodiment-12
- source: US6021004A
- example: embodiment 12
- type: zoom lens
- elements: 4
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- focal_length_mm: 5.7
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
- Image: surface 14, plane.

| position | d7 | d13 | entrance pupil diameter | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|---|
| 1 | -34.71 | 13 | 1.5 | 23.4 | 14.5 | 19.1 |
| 2 | -29.12 | 14.42 | 1.9 | 19.1 | 11.7 | 15.5 |
| 3 | -25.68 | 15.83 | 2.2 | 16.1 | 9.8 | 13.0 |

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
| 9 | off-axis conic | infinity | -7.0710678 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | off-axis conic | infinity | 0 | mirror | surface 5 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | d13 | air | helper plane for the zoom step, not in the patent |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 9 | surface 11 |
|---|---|---|---|---|
| a | -298.091 | 488.259 | -51.6839 | 20.6473 |
| b | -12.5116 | 17.3371 | -33.4488 | -256.46 |
| t (deg) | -32.2288 | 38.717 | 31.5288 | 60.9634 |
| x^2 y^1 | 1.353230E-05 | 7.000940E-05 | 3.619540E-04 | 4.124490E-04 |
| x^0 y^3 | -6.419300E-04 | -2.420940E-04 | 4.959630E-05 | 2.568620E-04 |
| x^4 y^0 | 3.503760E-06 | -6.810380E-05 | 2.287800E-05 | 2.756770E-06 |
| x^2 y^2 | 6.792480E-05 | 4.197200E-05 | 5.582450E-05 | 2.359160E-05 |
| x^0 y^4 | -1.628350E-05 | -3.437670E-05 | 9.132750E-06 | -1.876650E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -45 | 0 | 0 | decenter first |
| 4 | 0 | -8.4852814 | -90 | 0 | 0 | decenter first |
| 6 | 0 | 0 | 135 | 0 | 0 | decenter first |
| 8 | 0 | 0 | -135 | 0 | 0 | decenter first |
| 10 | 0 | 7.0710678 | 90 | 0 | 0 | decenter first |
| 12 | 0 | 0 | 45 | 0 | 0 | decenter first |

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

- The patent prints the angles of surface 3 (45 degrees), surface 4 (45 degrees) without their
  sign. The right angle follows from the printed places of the surfaces and the law of reflection:
  -45, -45 degrees.
- US6636360B1 prints two terms of the last mirror differently: C_03 = 3.86551e-04 and C_21 =
  5.20330e-04. With those of this patent the picture is up to three times as sharp.
- The patent prints D1 = 2.74, copied from embodiment 5. The printed places of surfaces 1 and 2
  give 8.74, which is used here.
- Check: rays with the printed stop size were traced for all fields and positions. They meet
  within 0.019 to 0.082 mm (rms diameter).
- Focal length: the patent prints none. Traced with rays close to the middle ray it is 5.70 mm in
  x and 5.88 mm in y at the wide end, 8.39 and 8.79 mm at the long end.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
