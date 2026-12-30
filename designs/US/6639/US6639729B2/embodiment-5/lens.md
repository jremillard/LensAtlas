# Folded zoom lens with freeform mirrors, 2.0x

- lens: US6639729B2/embodiment-5
- source: US6639729B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- focal_length_mm: 5.98
- half_field_deg: 23.4
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens for a small video camera. The light goes through blocks of glass, or past mirrors in
air, with curved mirrors that are tilted and have no axis of symmetry, only a plane. The blocks
move along one direction to zoom. By Canon, from the patent "Reflecting type of zoom lens".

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
  distances here were calculated from these numbers.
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
- Image: surface 16, plane.

| position | d8 | d15 | entrance pupil diameter | half field (deg) | field x (deg) | field y (deg) |
|---|---|---|---|---|---|---|
| 1 | 6.83 | 5.69 | 2.0 | 23.4 | 14.5 | 19.1 |
| 2 | 2.81 | 9.65 | 3.0 | 16.1 | 9.8 | 13.0 |
| 3 | 0.71 | 13.66 | 4.0 | 12.2 | 7.4 | 9.8 |

Position 1 is the wide end, 3 the telephoto end. The half field is the corner, where the fields x and y come together.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 2.74 | air | stop, surface 1 in the patent |
| 2 | sphere | -18.881 | 6 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | off-axis conic | infinity | -9.064815 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | off-axis conic | infinity | 7.2504623 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | sphere | -20 | d8 | air | surface 5 in the patent |
| 9 | sphere | 20 | 8.5 | 1.51633 / 64.15 | surface 6 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | off-axis conic | infinity | -9.064815 | mirror | mirror inside the prism, surface 7 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | off-axis conic | infinity | 7.2504623 | mirror | mirror inside the prism, surface 8 in the patent |
| 14 | coordinate break |  | 0 |  |  |
| 15 | sphere | -21.267 | d15 | air | surface 9 in the patent |
| 16 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 11 | surface 13 |
|---|---|---|---|---|
| a | -13.4677 | -3.30421 | 11.1832 | 25.5234 |
| b | -41.1138 | 2.84464 | -7.18551 | -152.536 |
| t (deg) | 22.1286 | -31.0932 | -24.456 | -30.041 |
| x^2 y^1 | -1.860360E-04 | 5.544230E-04 | 8.862400E-04 | 5.485670E-04 |
| x^0 y^3 | -1.502020E-04 | 0.00125682 | 7.667400E-04 | 5.177180E-04 |
| x^4 y^0 | -2.887910E-05 | 1.487550E-04 | -4.029130E-06 | -2.017760E-05 |
| x^2 y^2 | 3.126910E-05 | 1.943710E-04 | 4.930240E-05 | -9.311870E-06 |
| x^0 y^4 | -2.910750E-05 | -1.861750E-04 | 2.938670E-05 | -2.629300E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 5 | 0 | -4.2248822 | 0 | 0 | 0 | decenter first |
| 7 | 0 | -3.3809461 | 25 | 0 | 0 | decenter first |
| 10 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 12 | 0 | -4.2248822 | 0 | 0 | 0 | decenter first |
| 14 | 0 | -3.3809461 | 25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center1 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 1, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y1 | image height in y, mean of the two sides | position 1, fields (0, 19.1) and (0, -19.1) | 2.0 | mm | 0.1 | printed | image size and angle of view |
| height_x1 | image height in x | position 1, field (14.5, 0) | 1.5 | mm | 0.075 | printed | image size and angle of view |
| center2 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 2, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y2 | image height in y, mean of the two sides | position 2, fields (0, 13) and (0, -13) | 2.0 | mm | 0.1 | printed | image size and angle of view |
| height_x2 | image height in x | position 2, field (9.8, 0) | 1.5 | mm | 0.075 | printed | image size and angle of view |
| center3 | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | position 3, field (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y3 | image height in y, mean of the two sides | position 3, fields (0, 9.8) and (0, -9.8) | 2.0 | mm | 0.1 | printed | image size and angle of view |
| height_x3 | image height in x | position 3, field (7.4, 0) | 1.5 | mm | 0.075 | printed | image size and angle of view |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays with the printed stop size were traced for all fields and positions. They meet
  within 0.012 to 0.080 mm (rms diameter).
- Focal length: the patent prints none for this one. Traced with rays close to the middle ray it
  is 5.98 mm in x and 5.99 mm in y at the wide end, 11.61 and 11.57 mm at the long end.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
