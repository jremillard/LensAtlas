# Folded zoom lens with 4 mirrors in air, 1.5x

- lens: US6636360B1/embodiment-9
- source: US6636360B1
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 0
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 3
- object: infinity
- focal_length_mm: 6.05
- half_field_deg: 23.4
- wavelength_um: 0.58756
- reading: AI

## Description

A zoom lens made only of four curved mirrors in air. Two pairs of tilted mirrors move along one
direction to zoom. There is no glass at all, so there is no color error. The mirrors have no axis
of symmetry, only a plane. By Canon, from the patent "Reflecting type of zoom optical system".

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
- Image: surface 14, plane.

| position | d7 | d13 | entrance pupil diameter | half field (deg) | half field x (deg) | half field y (deg) |
|---|---|---|---|---|---|---|
| 1 | 23.19 | 13 | 1.5 | 23.4 | 19.1 | 14.5 |
| 2 | 19.64 | 14.74 | 1.8 | 19.1 | 15.5 | 11.7 |
| 3 | 17.16 | 16.59 | 2.2 | 16.1 | 13.0 | 9.8 |

Position 1 is the wide end, 3 the telephoto end. The half field is that of the corner, with the angles in x and y after it.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 8.74 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | off-axis conic | infinity | -9.064815 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | off-axis conic | infinity | 0 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | sphere | infinity | d7 | air | flat helper plane, upright, at the mirror in front of it, surface 3 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | off-axis conic | infinity | -9.064815 | mirror | surface 4 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | off-axis conic | infinity | 0 | mirror | surface 5 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity | d13 | air | flat helper plane, upright, at the mirror in front of it, surface 5 in the patent |
| 14 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 9 | surface 11 |
|---|---|---|---|---|
| a | -259.864 | 16.0603 | -186.291 | -20.8325 |
| b | -7.87075 | 141.145 | -17.6943 | 10.4872 |
| t (deg) | -31.0132 | 45.1434 | 24.2099 | 20.5417 |
| x^2 y^1 | -0.00293517 | 0.00214115 | 3.759990E-04 | 0.00143001 |
| x^0 y^3 | 5.913460E-04 | 8.203750E-05 | 1.174850E-04 | 2.498390E-04 |
| x^4 y^0 | -1.434230E-04 | -3.061310E-04 | 4.070580E-06 | -1.999740E-05 |
| x^2 y^2 | -2.828030E-04 | 8.380130E-04 | 3.878150E-06 | -1.025750E-04 |
| x^0 y^4 | 6.173460E-05 | -3.006030E-05 | 2.205570E-05 | 1.124430E-05 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 4 | 0 | -4.2248822 | 0 | 0 | 0 | decenter first |
| 6 | 0 | 0 | 25 | 0 | 0 | decenter first |
| 8 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 10 | 0 | -4.2248822 | 0 | 0 | 0 | decenter first |
| 12 | 0 | 0 | 25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y | image height in y, mean of the two sides | position 1, (0, 14.5) and (0, -14.5) | 1.5 | mm | 0.075 | printed | data of the embodiment, image size |
| height_x | image height in x | position 1, (19.1, 0) | 2.0 | mm | 0.1 | printed | data of the embodiment, image size |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.174,
  0.197, 0.115 mm or better (rms diameter) at the three positions.
- Focal length: the patent prints none for it. 6.05 mm was traced with a ray close to the middle
  ray at the wide end (in y it is 5.87 mm); at the telephoto end it is 8.66 mm.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
