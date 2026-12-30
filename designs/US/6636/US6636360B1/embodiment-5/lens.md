# Folded zoom lens with 4 mirrors in two blocks, 2.0x

- lens: US6636360B1/embodiment-5
- source: US6636360B1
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

A zoom lens from two blocks of glass or plastic with two mirrors each and curved faces where the
light goes in and out. The light is thrown to and fro inside the blocks. Both blocks move along
one direction to zoom. The mirrors are tilted and have no axis of symmetry, only a plane. By
Canon, from the patent "Reflecting type of zoom optical system".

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
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 16, plane.

| position | d8 | d15 | entrance pupil diameter | half field (deg) | half field x (deg) | half field y (deg) |
|---|---|---|---|---|---|---|
| 1 | 6.83 | 5.69 | 2 | 23.4 | 19.1 | 14.5 |
| 2 | 2.81 | 9.65 | 3 | 16.1 | 13 | 9.8 |
| 3 | 0.71 | 13.66 | 4 | 12.2 | 9.8 | 7.4 |

Position 1 is the wide end, 3 the telephoto end. The half field is that of the corner, with the angles in x and y after it.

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
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y | image height in y, mean of the two sides | position 1, (0, 14.5) and (0, -14.5) | 1.5 | mm | 0.075 | printed | data of the embodiment, image size |
| height_x | image height in x | position 1, (19.1, 0) | 2.0 | mm | 0.1 | printed | data of the embodiment, image size |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- US6636360B1 leaves out b of surface R8. It is taken from US6639729B2 (-1.52536e+02), which has
  the same table.
- Check: rays through the stop were traced to the image for all fields. They meet within 0.078,
  0.056, 0.066 mm or better (rms diameter) at the three positions.
- Focal length: the patent prints none for it. 5.98 mm was traced with a ray close to the middle
  ray at the wide end (in y it is 5.99 mm); at the telephoto end it is 11.61 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
