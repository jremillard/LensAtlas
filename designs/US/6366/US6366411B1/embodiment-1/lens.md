# Folded camera lens with 4 mirrors in one block, 4.27 mm, 52.6 x 40.6 degrees

- lens: US6366411B1/embodiment-1
- source: US6366411B1
- example: Embodiment 1, in text.md
- type: camera lens, folded
- elements: 2
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- half_field_deg: 31.7
- wavelength_um: 0.58756
- reading: AI

## Description

A camera lens in one block: a piece of glass or plastic with a curved face where the light goes
in, four curved mirrors that throw it to and fro inside, and a curved face where it goes out. The
mirrors are tilted and have no axis of symmetry, only a plane. A plate stands in front of the
sensor. By Canon, from the patent "Reflecting type optical system".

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
- Entrance pupil diameter 2.
- Fields, field angle in deg as (x, y): (0, 0), (0, 26.3), (0, -26.3), (20.3, 0), (20.3, 26.3),
  (20.3, -26.3).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 15, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 3.4 | air | stop, surface 1 in the patent |
| 2 | sphere | -4.887 | 7 | 1.51633 / 64.15 | surface 2 in the patent |
| 3 | coordinate break |  | 0 |  |  |
| 4 | off-axis conic | infinity | -9.064815 | mirror | mirror inside the prism, surface 3 in the patent |
| 5 | coordinate break |  | 0 |  |  |
| 6 | off-axis conic | infinity | 7.6601943 | mirror | mirror inside the prism, surface 4 in the patent |
| 7 | coordinate break |  | 0 |  |  |
| 8 | off-axis conic | infinity | -6.5075 | mirror | mirror inside the prism, surface 5 in the patent |
| 9 | coordinate break |  | 0 |  |  |
| 10 | off-axis conic | infinity | 6.3441545 | mirror | mirror inside the prism, surface 6 in the patent |
| 11 | coordinate break |  | 0 |  |  |
| 12 | sphere | -6.524 | 5 | air | surface 7 in the patent |
| 13 | sphere | infinity | 0 | 1.51633 / 64.15 | surface 8 in the patent |
| 14 | sphere | infinity | 2.07 | air | surface 9 in the patent |
| 15 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 4 | surface 6 | surface 8 | surface 10 |
|---|---|---|---|---|
| a | -16.1839 | -2.50732 | -95.3779 | 5.05342 |
| b | -12.5665 | 2.52739 | -35.3371 | -8.31188 |
| t (deg) | 25.9881 | -80.4837 | 43.5207 | -22.4737 |
| x^2 y^1 | 4.613070E-04 | 0.00486323 | -0.00126967 | -0.00117474 |
| x^0 y^3 | -1.383280E-04 | 0.00115553 | 3.530740E-04 | -5.598660E-04 |
| x^4 y^0 | 1.021690E-05 | -6.898330E-04 | -8.129410E-05 | -1.353700E-04 |
| x^2 y^2 | 7.649060E-05 | -2.577910E-04 | -3.469210E-04 | -2.097500E-04 |
| x^0 y^4 | 9.027630E-06 | -1.259720E-04 | -2.028320E-05 | -1.394010E-04 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 3 | 0 | 0 | -25 | 0 | 0 | decenter first |
| 5 | 0 | -4.2248822 | 15 | 0 | 0 | decenter first |
| 7 | 0 | -6.427832 | 0 | 0 | 0 | decenter first |
| 9 | 0 | -5.4629794 | -15 | 0 | 0 | decenter first |
| 11 | 0 | -2.9583278 | 25 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |
| height_y | image height in y, mean of the two sides | (0, 26.3) and (0, -26.3) | 2.0 | mm | 0.1 | printed | data of the embodiment, image size |
| height_x | image height in x | (20.3, 0) | 1.5 | mm | 0.075 | printed | data of the embodiment, image size |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.055 to
  0.132 mm (rms diameter).
- Focal length: the patent prints none for it. 4.27 mm was traced with a ray close to the middle
  ray (in y it is 4.29 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
