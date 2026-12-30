# Folded camera lens with 4 mirrors in air, 6.07 mm, 38.2 x 29 degrees

- lens: US6842280B2/embodiment-9
- source: US6842280B2
- example: Embodiment 9, in text.md
- type: camera lens, folded
- elements: 0
- surfaces: sphere, off-axis conic with XY polynomial, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 6.07
- half_field_deg: 23.4
- wavelength_um: 0.58756
- reading: AI

## Description

Four curved mirrors in air, tilted and without an axis of symmetry, form a picture. There is no
glass at all, so there is no color error. By Canon, from the patent "Optical element and optical
apparatus".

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
- Entrance pupil diameter 1.5.
- Fields, field angle in deg as (x, y): (0, 0), (0, 19.1), (0, -19.1), (14.5, 0), (14.5, 19.1),
  (14.5, -19.1).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 11, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 6.91 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | off-axis conic | infinity | -8.8728636 | mirror | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | off-axis conic | infinity | 21.8624564 | mirror | surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | off-axis conic | infinity | -8.2061392 | mirror | surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | off-axis conic | infinity | 11.1634051 | mirror | surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| term | surface 3 | surface 5 | surface 7 | surface 9 |
|---|---|---|---|---|
| a | -1460.39 | 12.6931 | -261.453 | -22.1549 |
| b | -8.02682 | 42.0864 | -18.1578 | 10.1587 |
| t (deg) | -42.0029 | 34.9006 | 23.306 | -2.84332 |
| x^2 y^1 | -0.00246091 | 0.00425104 | 6.870080E-05 | 8.897930E-04 |
| x^0 y^3 | 3.674050E-04 | 3.625520E-04 | 2.439350E-04 | 5.073720E-04 |
| x^4 y^0 | -1.121010E-04 | -1.067130E-04 | 1.306740E-05 | 2.861290E-05 |
| x^2 y^2 | -5.656050E-04 | -4.162020E-04 | -9.340360E-07 | -6.313900E-05 |
| x^0 y^4 | 7.604730E-06 | -1.547190E-04 | 1.495210E-05 | -2.951230E-06 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | 0 | -28 | 0 | 0 | decenter first |
| 4 | 0 | -4.7165233 | -5.47 | 0 | 0 | decenter first |
| 6 | 0 | -9.0714223 | 0.47 | 0 | 0 | decenter first |
| 8 | 0 | -3.3274284 | 5.46 | 0 | 0 | decenter first |
| 10 | 0 | -5.82121 | 27.54 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| center | place where the ray through the middle of the stop, straight ahead, meets the image, distance from its middle | (0, 0) | 0 | mm | 0.02 | printed | place of the image in the table |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- Check: rays through the stop were traced to the image for all fields. They meet within 0.019 to
  0.032 mm (rms diameter).
- Focal length: the patent prints none for it. 6.07 mm was traced with a ray close to the middle
  ray (in y it is 6.05 mm).
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
